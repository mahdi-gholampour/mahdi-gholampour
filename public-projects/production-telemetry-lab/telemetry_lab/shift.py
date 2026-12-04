"""Validate snapshots, persist cumulative counts, calculate one shift."""
from dataclasses import dataclass, astuple
from pathlib import Path
import sqlite3

INTERVALS = 30
SECONDS = 60
IDEAL_CYCLE_SECONDS = 2
STATES = {0: "Not scheduled", 1: "Running", 2: "Mechanical stop", 3: "Material stop"}


class DataError(ValueError):
    pass


@dataclass(frozen=True)
class Sample:
    seq: int
    seconds: int
    state: int
    total: int
    rejects: int
    temp_tenths: int
    quality: int

    def validate(self):
        if any(type(x) is not int for x in astuple(self)):
            raise DataError("Registers must decode to integers")
        if not 1 <= self.seq <= INTERVALS or self.seconds != SECONDS or self.state not in STATES:
            raise DataError("Interval contract mismatch")
        if not 0 <= self.rejects <= self.total <= 0xffffffff:
            raise DataError("Invalid cumulative counts")
        if not 0 <= self.temp_tenths <= 65535 or self.quality not in (0, 1):
            raise DataError("Invalid sensor metadata")
        return self

    def registers(self):
        self.validate()
        return (self.seq, self.seconds, self.state, self.total >> 16, self.total & 65535,
                self.rejects >> 16, self.rejects & 65535, self.temp_tenths, self.quality)

    @classmethod
    def from_registers(cls, raw):
        if len(raw) != 9 or any(type(x) is not int or not 0 <= x <= 65535 for x in raw):
            raise DataError("Expected nine unsigned registers")
        seq, sec, state, hi, lo, rhi, rlo, temp, quality = raw
        return cls(seq, sec, state, (hi << 16) | lo, (rhi << 16) | rlo, temp, quality).validate()


def scenario():
    """Fictional 30-minute schedule, one fixed ideal cycle."""
    total = rejects = 0
    for seq in range(1, INTERVALS + 1):
        state = 0 if 16 <= seq <= 18 else 2 if 7 <= seq <= 9 else 3 if 23 <= seq <= 25 else 1
        if state == 1:
            total += 24 if 19 <= seq <= 22 else 27
            rejects += int(seq % 4 == 0)
        yield Sample(seq, SECONDS, state, total, rejects, 610 + (seq * 7) % 46, 1)


class Historian:
    """One simulated shift per database. Identical replay is idempotent."""
    def __init__(self, path):
        self.db = sqlite3.connect(Path(path))
        self.db.execute("""CREATE TABLE IF NOT EXISTS samples (
            seq INTEGER PRIMARY KEY, seconds INTEGER NOT NULL, state INTEGER NOT NULL,
            total INTEGER NOT NULL, rejects INTEGER NOT NULL, temp_tenths INTEGER NOT NULL,
            quality INTEGER NOT NULL
        )""")
        self.db.commit()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.db.close()

    def ingest(self, sample):
        sample.validate()
        with self.db:
            row = self.db.execute("SELECT * FROM samples WHERE seq=?", (sample.seq,)).fetchone()
            if row is not None:
                if row != astuple(sample):
                    raise DataError("Conflicting replay for interval")
                return False
            self.db.execute("INSERT INTO samples VALUES (?,?,?,?,?,?,?)", astuple(sample))
        return True

    def samples(self):
        return [Sample(*row) for row in self.db.execute("SELECT * FROM samples ORDER BY seq")]


def analyze(samples):
    """Withhold KPIs on gaps, bad quality, reset or impossible counts."""
    samples = list(samples)
    sequences = [s.validate().seq for s in samples]
    missing = sorted(set(range(1, INTERVALS + 1)) - set(sequences))
    errors = []
    if sequences != sorted(set(sequences)):
        errors.append("Duplicate or unordered interval")
    if missing:
        errors.append("Missing intervals: " + ", ".join(map(str, missing)))
    if any(s.quality != 1 for s in samples):
        errors.append("Invalid measurement quality")
    report = {"scope": "Simulated single-product shift; no factory connection.",
              "expected_intervals": INTERVALS, "received_intervals": len(samples),
              "missing_intervals": missing, "data_errors": errors, "intervals": [],
              "status": "incomplete" if errors else "complete", "kpi": None}
    if errors:
        return report
    previous_total = previous_rejects = 0
    planned = running = total = rejects = 0
    losses = {"Mechanical stop": 0, "Material stop": 0}
    for s in samples:
        dt, dr = s.total - previous_total, s.rejects - previous_rejects
        if dt < 0 or not 0 <= dr <= dt:
            errors.append(f"Counter reset or invalid rejects at {s.seq}")
        if s.state != 1 and (dt != 0 or dr != 0):
            errors.append(f"Parts counted outside running state at {s.seq}")
        if dt * IDEAL_CYCLE_SECONDS > s.seconds:
            errors.append(f"Count exceeds ideal capacity at {s.seq}")
        planned += s.seconds if s.state != 0 else 0
        running += s.seconds if s.state == 1 else 0
        total += dt
        rejects += dr
        if s.state in (2, 3):
            losses[STATES[s.state]] += s.seconds
        report["intervals"].append({"interval": s.seq, "state": STATES[s.state],
                                    "duration_seconds": s.seconds, "parts": dt, "rejects": dr,
                                    "temperature_c": s.temp_tenths / 10})
        previous_total, previous_rejects = s.total, s.rejects
    if errors:
        report["status"] = "incomplete"
        report["intervals"] = []
        return report
    good = total - rejects
    if not planned:
        report["status"] = "no_planned_production"
        return report
    def ratio(n, d):
        return n / d if d else None
    report["kpi"] = {
        "planned_seconds": planned, "run_seconds": running, "total_parts": total, "good_parts": good,
        "reject_parts": rejects, "ideal_cycle_seconds": IDEAL_CYCLE_SECONDS,
        "availability": ratio(running, planned), "performance": ratio(IDEAL_CYCLE_SECONDS * total, running),
        "quality": ratio(good, total), "oee": ratio(IDEAL_CYCLE_SECONDS * good, planned),
        "loss_seconds": {**losses, "Speed loss": running - IDEAL_CYCLE_SECONDS * total,
                         "Reject loss": IDEAL_CYCLE_SECONDS * rejects},
        "fully_productive_seconds": IDEAL_CYCLE_SECONDS * good,
    }
    return report
