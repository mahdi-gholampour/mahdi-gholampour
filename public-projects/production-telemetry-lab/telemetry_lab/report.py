"""Generate an inspectable, responsive report from actual historian output."""
from html import escape
from pathlib import Path

CSS = """
*{box-sizing:border-box}body{margin:0;background:#f3f6f7;color:#162c38;font:15px/1.5 system-ui,sans-serif}
main{max-width:1180px;margin:auto;padding:28px 24px 60px}header{background:#12333d;color:#fff;padding:26px 30px;border-radius:12px}
h1{font-size:clamp(26px,4vw,40px);margin:8px 0 4px;line-height:1.15}h2{font-size:19px;margin:0 0 14px}p{margin:6px 0}
.eyebrow{font-size:12px;letter-spacing:1.6px;font-weight:700;color:#a6e2d9}.sub{color:#d2e7e8}
.status{background:#e5f3ed;border-left:4px solid #197a60;padding:13px 15px;margin:16px 0;border-radius:4px}
.status.bad{background:#fff1df;border-color:#a35812}.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:18px 0}
.card,section{background:white;border:1px solid #d6e0e3;padding:18px;border-radius:9px}
.metric{font-size:32px;font-weight:730;font-variant-numeric:tabular-nums;line-height:1.25}.small{color:#536b75;font-size:13px}
section{margin:12px 0}.two{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:12px}
.timeline{display:grid;grid-template-columns:repeat(30,minmax(0,1fr));gap:3px;margin:16px 0 8px}
.tick{height:36px;border-radius:3px}.running{background:#26836d}.mechanical-stop{background:#c66b41}.material-stop{background:#d5a840}.not-scheduled{background:#b4c3c9}
.legend{display:flex;flex-wrap:wrap;gap:12px;font-size:12px}.dot{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:5px}
.loss{display:grid;grid-template-columns:minmax(85px,1fr) minmax(30px,1.3fr) 64px;gap:8px;align-items:center;margin:10px 0;font-size:13px}
.track{background:#edf1f3;border-radius:3px;height:15px}.bar{height:15px;background:#337e88;border-radius:3px}
table{width:100%;border-collapse:collapse;font-size:13px}th,td{text-align:left;padding:7px;border-bottom:1px solid #e1e8eb}th{color:#3f5965}
footer{color:#536b75;font-size:12px;margin-top:20px}a{color:#126575}details{margin-top:8px}
@media(max-width:680px){main{padding:14px 12px 30px}header{padding:20px}.cards{grid-template-columns:repeat(2,minmax(0,1fr))}
.two{grid-template-columns:1fr}.card,section{padding:12px}.metric{font-size:26px}.timeline{gap:2px}.tick{height:24px}th,td{font-size:11px;padding:4px}}
"""


def pct(value):
    return "N/A" if value is None else f"{100 * value:.1f}%"


def safe(x):
    return escape(str(x), quote=True)


def write_report(report, path):
    k = report["kpi"]
    status = report["status"]
    body = ('<header><div class="eyebrow">PRODUCTION TELEMETRY LAB / SIMULATED SHIFT 01</div>'
            '<h1>Shift performance &amp; production losses</h1><p class="sub">'
            'Read-only loopback Modbus/TCP → validated SQLite historian → OEE report</p></header>')
    body += '<div class="status' + ('' if status == 'complete' and k else ' bad') + '" role="status"><strong>'
    body += safe(status.replace("_", " ").upper()) + '</strong> · ' + str(report["received_intervals"])
    body += ' / ' + str(report["expected_intervals"]) + ' expected intervals. '
    if not k:
        body += 'KPIs withheld; missing or invalid evidence must not become a production result.</div>'
        body += '<section><h2>Data quality gate</h2><ul>' + ''.join('<li>' + safe(e) + '</li>' for e in report["data_errors"]) + '</ul></section>'
    else:
        body += 'Validated sequential counts and quality flags.</div>'
        cards = [("Overall equipment effectiveness", k["oee"]), ("Availability", k["availability"]),
                 ("Performance", k["performance"]), ("First-pass quality", k["quality"])]
        body += '<div class="cards">' + ''.join(
            '<div class="card"><div class="small">' + name + '</div><div class="metric" data-metric="' + name.lower().replace(" ", "-") + '">' + pct(value) + '</div></div>'
            for name, value in cards) + '</div>'
        body += '<div class="two"><section><h2>30-minute shift timeline</h2><p class="small">Each block is one minute; unscheduled break is excluded from planned production.</p><div class="timeline" aria-label="Shift interval states">'
        for r in report["intervals"]:
            state = r["state"]
            body += '<span class="tick ' + state.lower().replace(" ", "-") + '" title="' + safe(f'Minute {r["interval"]}: {state}') + '"></span>'
        body += '</div><div class="legend">'
        for state in ("Running", "Mechanical stop", "Material stop", "Not scheduled"):
            body += '<span><i class="dot ' + state.lower().replace(" ", "-") + '"></i>' + state + '</span>'
        body += '</div><p><strong>' + str(k["good_parts"]) + '</strong> good / ' + str(k["total_parts"]) + ' total parts · ' + str(k["reject_parts"]) + ' rejects</p>'
        body += '<p class="small">Planned ' + str(k["planned_seconds"] // 60) + ' min · running ' + str(k["run_seconds"] // 60) + ' min · ideal cycle 2 s</p></section>'
        body += '<section><h2>Where production time went</h2><p class="small">Loss components, ranked by equivalent seconds</p>'
        for reason, seconds in sorted(k["loss_seconds"].items(), key=lambda x: (-x[1], x[0])):
            width = 100 * seconds / max(1, max(k["loss_seconds"].values()))
            body += '<div class="loss"><span>' + safe(reason) + '</span><div class="track"><div class="bar" style="width:' + f'{width:.4f}%' + '"></div></div><strong>' + f'{seconds/60:.1f} min' + '</strong></div>'
        body += '</section></div><section><h2>Interval evidence</h2><p class="small">Measured by the local simulator, not a physical machine. Export: intervals.csv and shift-report.json.</p><details><summary>Inspect all 30 historian intervals</summary><table><thead><tr><th>Minute</th><th>State</th><th>Parts</th><th>Rejects</th><th>Temp °C</th></tr></thead><tbody>'
        for row in report["intervals"]:
            body += '<tr>' + ''.join('<td>' + safe(row[key]) + '</td>' for key in ("interval", "state", "parts", "rejects", "temperature_c")) + '</tr>'
        body += '</tbody></table></details></section>'
    body += '<footer>Fictional input registers · local protocol exercise, not a PLC integration certification · no production deployment or savings claim. OEE uses one fixed ideal cycle. <a href="shift-report.json">JSON evidence</a> · <a href="intervals.csv">CSV evidence</a></footer>'
    page = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Production telemetry | Shift report</title><style>' + CSS + '</style><body><main>' + body + '</main></body></html>'
    Path(path).write_text(page, encoding="utf-8")
