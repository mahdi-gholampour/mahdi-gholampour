"""Capture actual generated reports in Chromium."""
import base64
import hashlib
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright, expect


def main():
    root = Path(sys.argv[1]).resolve()
    out = root / "captures"
    out.mkdir(exist_ok=True)
    records = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for scenario, width, height in [("complete", 1280, 900), ("complete", 390, 844), ("missing", 1280, 800)]:
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            page.goto((root / scenario / "dashboard.html").as_uri())
            expect(page.get_by_role("heading", level=1)).to_have_count(1)
            report = json.loads((root / scenario / "shift-report.json").read_text())
            if scenario == "complete":
                expect(page.locator("[data-metric=overall-equipment-effectiveness]")).to_have_text(f"{report['kpi']['oee']*100:.1f}%")
                expect(page.locator(".tick")).to_have_count(30)
                page.locator("summary").click()
                expect(page.locator("tbody tr")).to_have_count(30)
                page.locator("summary").click()
            else:
                expect(page.get_by_role("status")).to_contain_text("KPIs withheld")
                expect(page.locator("[data-metric]")).to_have_count(0)
            if page.evaluate("document.documentElement.scrollWidth > window.innerWidth"):
                raise RuntimeError("Horizontal overflow")
            target = out / f"{scenario}-{width}.png"
            page.screenshot(path=str(target), full_page=True)
            records.append({"file": target.name, "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                            "width": width, "scenario": scenario})
            page.close()
        browser.close()
    (out / "captures.json").write_text(json.dumps(records, indent=2) + "\n")
    print("TELEMETRY_BROWSER", json.dumps(records))
    # Export only the generated fictional dashboard captures for durable review.
    for record in records:
        encoded = base64.b64encode((out / record["file"]).read_bytes()).decode("ascii")
        for start in range(0, len(encoded), 1000):
            print("TELEMETRY_CAPTURE", record["file"], encoded[start:start + 1000])


if __name__ == "__main__":
    main()
