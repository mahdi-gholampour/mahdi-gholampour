"""Check public evidence provenance and local Markdown paths without network access."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "public-projects/steel-surface-inspection-lab"
HUB = ROOT / "public-projects/quality-operations-hub"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    tracked = {p for p in tracked if p}
    links = 0
    broken = []
    for path in sorted(p for p in tracked if p.lower().endswith(".md")):
        document = (ROOT / path).read_text(encoding="utf-8")
        # Fenced code can contain illustrative Markdown; do not treat it as a link.
        document = re.sub(r"(?ms)^ *\x60{3,}.*?^ *\x60{3,}[^\n]*", "", document)
        links_in_doc = re.findall(r"\]\(([^)\s]+)\)", document)
        links_in_doc += re.findall(r'<(?:a|img)\b[^>]*?\b(?:href|src)="([^"]+)"', document, re.I)
        for link in links_in_doc:
            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|#|//", link):
                continue
            target = ((ROOT / path).parent / unquote(link.split("#", 1)[0])).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                broken.append([path, link])
            links += 1
    assert not broken, broken
    reference = json.loads((LAB / "evidence/gallery-provenance.json").read_text())
    assert sha256(LAB / "evidence" / reference["file"]) == reference["sha256"]
    v1 = json.loads((LAB / "evidence/v1-summary.json").read_text())
    assert sha256(LAB / "evidence/v1-gallery.png") == v1["source"]["gallery_sha256"]
    verification = json.loads((HUB / "evidence/verification.json").read_text())
    for screenshot in verification["screenshots"]:
        assert sha256(HUB / "evidence" / screenshot["file"]) == screenshot["sha256"]
    review = json.loads((ROOT / "docs/evidence/reviewer-provenance.json").read_text())
    for item in review["images"]:
        assert sha256(ROOT / item["path"]) == item["sha256"]
    assert (LAB / "evidence/example-inspection.json").read_bytes() == (
        HUB / "examples/inspection.json").read_bytes()
    # Check only maintained public assets; not a full secret/history scan.
    forbidden = [
        p for p in tracked
        if p.startswith("public-projects/") and (
            Path(p).suffix.lower() in {".sqlite3", ".db", ".pt", ".pth", ".onnx", ".pkl", ".zip", ".pdf"}
            or Path(p).name == ".env"
        )
    ]
    assert not forbidden, forbidden
    result = {
        "relative_path_links": links,
        "broken_relative_paths": len(broken),
        "verified_image_sha256": 2 + len(verification["screenshots"]) + len(review["images"]),
        "public_inspection_fixture_byte_match": True,
        "forbidden_asset_paths": forbidden,
        "scope": "Tracked Markdown local paths and recorded public evidence; no remote URL or anchor validation."
    }
    print("PORTFOLIO_EVIDENCE " + json.dumps(result, sort_keys=True))
    return result


if __name__ == "__main__":
    main()
