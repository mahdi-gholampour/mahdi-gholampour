"""Fresh generated image -> actual steel CLI -> HTTP import -> audited lifecycle."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SAMPLES_ROOT = Path(os.environ.get("PORTFOLIO_SAMPLES_ROOT", ROOT / "public-projects")).resolve()
LAB = SAMPLES_ROOT / "steel-surface-inspection-lab"
HUB = SAMPLES_ROOT / "quality-operations-hub"
sys.path[:0] = [str(LAB), str(HUB)]

from PIL import Image
from steel_inspection.simulator import make_sample
from quality_hub.demo import seed
from quality_hub.web import create_app
from quality_hub.db import connection
from quality_hub.service import incident, history


def main(bundle=None):
    if not __debug__:
        raise RuntimeError('Verification requires assertions enabled')
    if bundle is not None:
        bundle = Path(bundle)
        bundle.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        # Different from the original index-zero public evidence.
        sample = make_sample("test-v2", "scratch", 1)
        image = root / "frame.png"
        Image.fromarray(sample.image).save(image)
        selected = json.loads((LAB / "evidence/v2-summary.json").read_text())["calibration"]["detrended"]["selected"]
        config = root / "settings.json"
        config.write_text(json.dumps(selected))
        run = subprocess.run(
            [sys.executable, "-m", "steel_inspection", "inspect", str(image),
             "--config", str(config), "--output", str(root / "inspection")],
            cwd=LAB, capture_output=True, text=True, timeout=30, check=True,
        )
        raw = (root / "inspection/inspection.json").read_bytes()
        record = json.loads(raw)
        assert record == json.loads(run.stdout)
        assert record["status"] == "review_required" and record["flagged_pixels"] > 0
        assert record["image_sha256"] == hashlib.sha256(image.read_bytes()).hexdigest()
        assert record["image_sha256"] != json.loads((HUB / "examples/inspection.json").read_text())["image_sha256"]

        db = root / "fresh.sqlite3"
        credentials = seed(db)  # Random and never printed or exported.
        app = create_app(db, secret_key="integration-test-only-not-a-real-secret-2604")
        app.testing = True
        client = app.test_client()

        def csrf():
            with client.session_transaction() as sess:
                return sess["csrf"]

        def login(role):
            client.get("/login")
            r = client.post("/login", data={"username": role, "password": credentials[role], "csrf": csrf()})
            assert r.status_code == 303

        login("operator")
        def upload(payload=raw, asset="CAM-INTEGRATION", batch="DEMO-FRESH"):
            return client.post("/incidents/import", data={
                "csrf": csrf(), "area": "inspection", "asset": asset,
                "batch": batch, "inspection": (io.BytesIO(payload), "inspection.json")
            })
        created = upload()
        assert created.status_code == 303, created.status_code
        iid = int(created.headers["Location"].rsplit("/", 1)[1])
        assert iid == 11
        duplicate = upload()
        assert duplicate.status_code == 303 and duplicate.headers["Location"] == created.headers["Location"]
        denied = client.post(f"/incidents/{iid}/assign", data={
            "csrf": csrf(), "team": "quality", "version": "1", "reason": "Unauthorized test"})
        assert denied.status_code == 403
        assert client.post("/logout", data={"csrf": csrf()}).status_code == 303
        login("engineer")
        assigned = client.post(f"/incidents/{iid}/assign", data={
            "csrf": csrf(), "team": "quality", "version": "1", "reason": "Review generated evidence"})
        assert assigned.status_code == 303
        stale = client.post(f"/incidents/{iid}/transition", data={
            "csrf": csrf(), "version": "1", "status": "investigating",
            "reason": "Stale form from before assignment",
        })
        assert stale.status_code == 409, stale.status_code
        for version, state in ((2, "investigating"), (3, "resolved"), (4, "closed")):
            r = client.post(f"/incidents/{iid}/transition", data={
                "csrf": csrf(), "version": str(version), "status": state,
                "reason": "Synthetic workflow verification"})
            assert r.status_code == 303
        api = client.get(f"/api/incidents/{iid}").json
        with connection(db) as conn:
            saved = incident(conn, iid)
            events = history(conn, iid)
            assert saved == api["incident"] and events == api["events"]
            assert conn.execute("SELECT count(*) FROM incidents").fetchone()[0] == 11
            assert saved["inspection"] == record
        assert saved["status"] == "closed" and saved["version"] == 5
        assert len(events) == 5 and [e["incident_version"] for e in events] == [5,4,3,2,1]
        assert saved["team"] == "quality"
        trace = [
            {"version": e["incident_version"], "event": e["kind"], "result": e["new_value"]}
            for e in reversed(events)
        ]
        assert [e["event"] for e in trace] == ["created", "assigned", "transition", "transition", "transition"]
        assert [e["result"] for e in trace] == ["open", "quality", "investigating", "resolved", "closed"]
        def export_case(name, frame, output, truth):
            if bundle is None:
                return
            case = bundle / name
            case.mkdir()
            copyfile(frame, case / "input.png")
            for filename in ("inspection.json", "mask.png", "overlay.png"):
                copyfile(output / filename, case / filename)
            Image.fromarray(truth.astype("uint8") * 255).save(case / "truth.png")

        export_case("scratch", image, root / "inspection", sample.truth)
        # Challenge the *same* public contract with a clean image and a bad
        # acquisition. A non-flagged image must not enter the incident queue.
        # An uninspectable image must enter review, not become a pass or reject.
        assert client.post("/logout", data={"csrf": csrf()}).status_code == 303
        login("operator")
        boundary_checks = []
        for name, split, expected, code, count in (
            ("clean", "test-v2", "no_anomaly_flagged", 400, 11),
            ("blank", "stress-v2", "uninspectable", 303, 12),
        ):
            other = make_sample(split, name, 1)
            frame = root / (name + ".png")
            Image.fromarray(other.image).save(frame)
            output = root / ("inspect-" + name)
            probe = subprocess.run(
                [sys.executable, "-m", "steel_inspection", "inspect", str(frame),
                 "--config", str(config), "--output", str(output)],
                cwd=LAB, capture_output=True, text=True, timeout=30, check=True,
            )
            payload = (output / "inspection.json").read_bytes()
            p = json.loads(payload)
            assert p == json.loads(probe.stdout)
            assert p["image_sha256"] == hashlib.sha256(frame.read_bytes()).hexdigest()
            assert p["status"] == expected and not p["regions"] and p["flagged_pixels"] == 0
            response = upload(payload, "CAM-" + name.upper(), "DEMO-" + name.upper())
            assert response.status_code == code, (name, response.status_code)
            with connection(db) as conn:
                assert conn.execute("SELECT count(*) FROM incidents").fetchone()[0] == count
                state = None
                if code == 303:
                    new_id = int(response.headers["Location"].rsplit("/", 1)[1])
                    reviewed = incident(conn, new_id)
                    assert reviewed["inspection"] == p
                    assert reviewed["status"] == "open" and reviewed["team"] is None
                    assert len(history(conn, new_id)) == 1
                    state = reviewed["status"]
            boundary_checks.append({
                "sample_id": other.sample_id,
                "case": name,
                "status": expected,
                "quality_reason": p["quality_reason"],
                "import_http_status": code,
                "incident_created": code == 303,
                "incident_state": state,
                "image_sha256": p["image_sha256"],
            })
            export_case(name, frame, output, other.truth)
        result = {
            "boundary_checks": boundary_checks,
            "sample_id": sample.sample_id,
            "image_sha256": record["image_sha256"],
            "flagged_pixels": record["flagged_pixels"],
            "regions": len(record["regions"]),
            "created_incident": iid,
            "duplicate_created_extra_incident": False,
            "operator_assignment_http_status": denied.status_code,
            "stale_transition_http_status": stale.status_code,
            "audit_trace": trace,
            "confirmed_team": saved["team"],
            "final_state": saved["status"],
            "record_version": saved["version"],
            "audit_events": len(events),
            "source_payload_matches": True,
            "scope": "Generated image, local CLI, Flask HTTP test client, temporary SQLite; no factory connection."
        }
        print("PORTFOLIO_INTEGRATION " + json.dumps(result, sort_keys=True))
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, help="Write the successful check as JSON.")
    args = parser.parse_args()
    result = main()
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
