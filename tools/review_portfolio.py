"""Build a self-contained, inspectable review of the existing public samples.

No factory connection, private data, server deployment or API keys. The output
contains only freshly executed synthetic examples, not copied result claims.
"""
import argparse
import base64
import hashlib
from html import escape
import json
import os
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

from check_integration import main as integration
from quality_hub.recovery import rehearse

ROOT = Path(__file__).resolve().parents[1]
SAMPLES_ROOT = Path(os.environ.get("PORTFOLIO_SAMPLES_ROOT", ROOT / "public-projects")).resolve()
RETAIL = SAMPLES_ROOT / "retail-observation-analytics"


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")


def run_retail(output):
    fixture = RETAIL / "examples/observation.json"
    command = [sys.executable, "-m", "inventory_analytics", str(fixture)]
    def invoke(args):
        return subprocess.run(args, cwd=RETAIL, check=True, capture_output=True, timeout=30).stdout
    raw = invoke(command)
    result = json.loads(raw)
    assert result == json.loads((RETAIL / "examples/expected-report.json").read_text())
    csv = invoke(command + ["--format", "review-csv"])
    assert csv == (RETAIL / "examples/expected-review.csv").read_bytes()
    (output / "retail-input.json").write_bytes(fixture.read_bytes())
    (output / "retail-report.json").write_bytes(raw)
    (output / "retail-review.csv").write_bytes(csv)
    return result


def uri(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def cases(result):
    by_name = {item["case"]: item for item in result["boundary_checks"]}
    return [
        ("clean", "No anomaly flagged", "No incident; HTTP " + str(by_name["clean"]["import_http_status"])),
        ("scratch", "Surface anomaly", "Human-reviewed incident; closed after five events"),
        ("blank", "Acquisition failure", "Open review incident; not an acceptance decision"),
    ]


def write_html(output, result, retail, recovery, commit):
    panels = []
    for name, label, decision in cases(result):
        p = output / "inspection" / name
        record = json.loads((p / "inspection.json").read_text())
        images = "".join(
            '<figure><img alt="' + escape(caption) + '" src="' + uri(p / filename)
            + '"><figcaption>' + escape(caption) + '</figcaption></figure>'
            for filename, caption in (("input.png", "Input"), ("truth.png", "Synthetic truth"),
                                      ("overlay.png", "Detector overlay"))
        )
        panels.append('<article><h3>' + escape(label) + '</h3><div class="triplet">' + images
                      + '</div><p>' + escape(decision) + '</p><p class="small">Status: '
                      + escape(record["status"]) + ' · Flagged pixels: '
                      + str(record["flagged_pixels"]) + '</p></article>')
    events = "".join("<li><strong>" + escape(e["event"]) + "</strong> — " + escape(e["result"])
                     + " (v" + str(e["version"]) + ")</li>" for e in result["audit_trace"])
    rows = "".join("<tr><td>" + escape(r["product"]) + "</td><td>" + str(r["observed_count"])
                   + "</td><td>" + escape(r["status"]) + "</td></tr>" for r in retail["inventory_review"])
    css = """*{box-sizing:border-box}body{margin:0;background:#f3f6f7;color:#152a38;font:16px/1.55 system-ui,sans-serif}
main{max-width:1040px;margin:auto;padding:28px 20px 60px}header{background:#102637;color:white;padding:28px;border-radius:12px}
h1{font-size:clamp(28px,5vw,46px);line-height:1.13;margin:10px 0}h2{font-size:24px;margin-top:34px}
h3{margin:0 0 12px}.eyebrow{font-size:13px;font-weight:700;letter-spacing:1.5px;color:#90dbe0}
article{background:white;border:1px solid #d5e0e5;padding:18px;border-radius:10px;margin:12px 0}
.triplet{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
figure{margin:0}img{width:100%;height:auto;border-radius:5px;display:block}figcaption,.small{font-size:13px;color:#4b6170}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:9px;border-bottom:1px solid #d5e0e5;overflow-wrap:anywhere}
th{background:#e8f0f3}.notice{border-left:4px solid #217783;padding:10px 14px;background:#e6f3f3}
code{overflow-wrap:anywhere;font-size:12px}a{color:#176271}@media(max-width:500px){main{padding:16px 12px}header{padding:18px}
article{padding:12px}.triplet{gap:4px}figcaption{font-size:11px}th,td{padding:5px;font-size:12px}}"""
    html = (
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Industrial digitalization | Executed portfolio review</title><style>' + css + '</style><main>'
        '<header><div class="eyebrow">MOHAMMAD MAHDI GHOLAMPOUR / PUBLIC ENGINEERING LAB</div>'
        '<h1>From observation to decision</h1><p>Actual synthetic CLI outputs, HTTP decisions and data review.</p></header>'
        '<p class="notice">AI-assisted local demonstrations. No production accuracy, factory connectivity, or physical stock accuracy is established.</p>'
        '<h2>01 / Inspection and information flow</h2>' + "".join(panels)
        + '<h2>02 / Traceable quality workflow</h2><article><p>Duplicate import: no extra incident. Operator assignment: HTTP '
        + str(result["operator_assignment_http_status"]) + '. Stale update: HTTP ' + str(result["stale_transition_http_status"])
        + '.</p><ol>' + events + '</ol><p>Stored source payload matches the detector output: '
        + ("yes" if result["source_payload_matches"] else "no") + '.</p></article>'
        '<h2>03 / Operational data review</h2><article><p>Six supplied fictional observations; '
        + str(retail["summary"]["retained_detections"]) + ' retained after filtering. Review states are not actual stock counts.</p>'
        '<table><thead><tr><th>Product</th><th>Observed</th><th>Review state</th></tr></thead><tbody>'
        + rows + '</tbody></table></article>'
        + '<h2>04 / Service recovery rehearsal</h2><article><p>SQLite integrity, references and event projection: '
        + escape(recovery["snapshot"]["integrity"]) + ', '
        + escape(recovery["snapshot"]["foreign_keys"]) + ', '
        + escape(recovery["snapshot"]["event_projection"]) + '.</p><p>Restored incident version '
        + str(recovery["restored_version"]) + '; one later source event is outside this snapshot. Authenticated read HTTP '
        + str(recovery["authenticated_read_http_status"]) + '; authorized update HTTP '
        + str(recovery["authorized_update_http_status"]) + '. The original source remained unchanged by recovery.</p>'
        + '<p class="small">Fictional temporary databases only. No measured RPO/RTO or SLA.</p></article>'
        + '<p class="small">Source commit: <code>' + escape(commit)
        + '</code>. Supporting JSON, CSV, input frames and SHA-256 manifest are included in the review bundle.</p></main></html>'
    )
    (output / "review.html").write_text(html, encoding="utf-8")


def preview(output, result):
    image = Image.new("RGB", (1080, 414), "#102637")
    draw = ImageDraw.Draw(image)
    big = ImageFont.load_default(size=34)
    medium = ImageFont.load_default(size=24)
    small = ImageFont.load_default(size=19)
    draw.text((24, 16), "ONE WORKFLOW / THREE DECISIONS", font=big, fill="#ffffff")
    draw.text((24, 60), "Fresh synthetic inputs | Actual detector + HTTP results", font=small, fill="#9ad7df")
    for index, (name, label, decision) in enumerate(cases(result)):
        x = 24 + 348 * index
        draw.rounded_rectangle((x, 102, x+336, 390), radius=12, fill="#1d384b")
        with Image.open(output / "inspection" / name / "overlay.png") as im:
            image.paste(im.convert("RGB").resize((312, 208), Image.Resampling.NEAREST), (x+12, 114))
        draw.text((x+12, 331), label, font=medium, fill="#ffffff")
        short = {"clean":"No incident", "scratch":"Reviewed and closed", "blank":"Open image-quality review"}[name]
        draw.text((x+12, 365), short, font=small, fill="#9ad7df")
    image.save(output / "preview.png", optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    result = integration(output / "inspection")
    retail = run_retail(output)
    recovery = rehearse()
    write_json(output / "recovery.json", recovery)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    write_json(output / "integration.json", result)
    write_html(output, result, retail, recovery, commit)
    preview(output, result)
    sources = {slug: subprocess.check_output(["git", "-C", str(SAMPLES_ROOT / slug), "rev-parse", "HEAD"], text=True).strip()
               for slug in ("quality-operations-hub", "steel-surface-inspection-lab", "retail-observation-analytics")}
    summary = {"commit": commit, "sample_source_commits": sources, "integration": result, "retail_summary": retail["summary"], "recovery": recovery,
               "preview_sha256": hashlib.sha256((output / "preview.png").read_bytes()).hexdigest(),
               "scope": "Synthetic local execution only. No private research assets."}
    write_json(output / "review.json", summary)
    manifest = "\n".join(
        hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.relative_to(output).as_posix()
        for p in sorted(output.rglob("*")) if p.is_file()
    ) + "\n"
    (output / "SHA256SUMS").write_text(manifest, encoding="utf-8")
    print("PORTFOLIO_REVIEW " + json.dumps(summary, sort_keys=True))
    # Export only the compact generated preview, never credentials, DBs or raw logs.
    encoded = base64.b64encode((output / "preview.png").read_bytes()).decode("ascii")
    for start in range(0, len(encoded), 1000):
        print("PORTFOLIO_REVIEW_PREVIEW " + encoded[start:start+1000])


if __name__ == "__main__":
    main()
