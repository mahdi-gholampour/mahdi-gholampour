"""Verify that the pinned public standalone sources match integrated samples."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs/evidence/standalone-snapshots.json"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], timeout=30)


def tracked(root):
    return {p for p in git(root, "ls-files", "-z").decode("utf-8").split("\0") if p}


def digest(root, path):
    p = root / path
    if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Not a regular in-tree file: {path}")
    return hashlib.sha256(p.read_bytes()).hexdigest()


def compare(embedded, checkout, project, embedded_paths, standalone_paths):
    def selected(path):
        return path in project["files"] or any(path.startswith(prefix) for prefix in project["path_prefixes"])
    a = {p for p in embedded_paths if selected(p)}
    b = {p for p in standalone_paths if selected(p)}
    if not a or a != b or not set(project["files"]).issubset(a):
        raise ValueError(f"Snapshot path mismatch: {project['slug']}: missing={sorted(a-b)} extra={sorted(b-a)}")
    different = [p for p in sorted(a) if digest(embedded, p) != digest(checkout, p)]
    if different:
        raise ValueError(f"Snapshot byte mismatch: {project['slug']}: {different}")
    return len(a)


def verify(checkouts, root=ROOT, manifest=MANIFEST):
    data = json.loads(manifest.read_text())
    parent_paths = tracked(root)
    results = []
    for project in data["projects"]:
        slug = project["slug"]
        folder = checkouts / slug
        expected = project["commit"]
        if git(folder, "rev-parse", "HEAD").decode().strip() != expected:
            raise ValueError(f"Unexpected checked-out revision: {slug}")
        if Path(git(folder, "rev-parse", "--show-toplevel").decode().strip()).resolve() != folder.resolve():
            raise ValueError(f"Not an independent checkout: {slug}")
        prefix = "public-projects/" + slug + "/"
        local = {p[len(prefix):] for p in parent_paths if p.startswith(prefix)}
        count = compare(root / "public-projects" / slug, folder, project, local, tracked(folder))
        results.append({"repository": project["repository"], "commit": expected, "matched_files": count})
    return {"projects": results, "scope": data["scope"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkouts", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()
    result = verify(args.checkouts.resolve())
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("STANDALONE_PARITY " + json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
