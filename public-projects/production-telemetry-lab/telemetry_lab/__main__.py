"""Run a deterministic accelerated shift over a real local TCP connection."""
import argparse
import csv
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
from .protocol import simulator, read_snapshot
from .shift import Historian, Sample, analyze, scenario
from .report import write_report


def execute(output, degraded=False):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    samples = list(scenario())
    duplicates = transactions = 0
    with Historian(output / "shift.sqlite3") as historian:
        with simulator(samples[0].registers()) as device:
            port = device.server_address[1]
            for sample in samples:
                if degraded and sample.seq == 12:
                    continue
                device.registers = sample.registers()
                for _ in range(2 if sample.seq == 5 else 1):
                    transactions += 1
                    decoded = Sample.from_registers(read_snapshot(port, transactions))
                    duplicates += not historian.ingest(decoded)
        stored = historian.samples()
        result = analyze(stored)
    result["tcp_transactions"] = transactions
    result["duplicate_replays_ignored"] = duplicates
    result["input_registers_per_transaction"] = 9
    result["protocol"] = "Modbus/TCP FC04, loopback only"
    (output / "shift-report.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    with (output / "intervals.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["seq", "seconds", "state", "total", "rejects", "temp_tenths", "quality"])
        writer.writeheader()
        writer.writerows(asdict(s) for s in stored)
    write_report(result, output / "dashboard.html")
    files = ("shift-report.json", "intervals.csv", "dashboard.html")
    (output / "SHA256SUMS").write_text("".join(
        hashlib.sha256((output / p).read_bytes()).hexdigest() + "  " + p + "\n" for p in files))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New directory")
    parser.add_argument("--scenario", choices=["complete", "missing"], default="complete")
    args = parser.parse_args()
    result = execute(args.output, args.scenario == "missing")
    print(json.dumps({k: v for k, v in result.items() if k != "intervals"}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
