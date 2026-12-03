#!/usr/bin/env bash
# Run in a clean Python environment from any working directory.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
case "${1:-}" in
  retail) dir="retail-observation-analytics"; pkg="inventory_analytics" ;;
  steel) dir="steel-surface-inspection-lab"; pkg="steel_inspection" ;;
  quality) dir="quality-operations-hub"; pkg="quality_hub" ;;
  *) echo "Usage: bash tools/verify_sample.sh retail|steel|quality" >&2; exit 2 ;;
esac
out="$root/outputs/qa/$dir"
mkdir -p "$out"
cd "$root/public-projects/$dir"
python -m pip install -r requirements.txt -r "$root/requirements-qa.txt"
python -m pip check
python -m ruff check --config "$root/ruff.toml" "$pkg" tests
python -m coverage run --branch --source="$pkg" -m unittest discover -s tests -v
python -m coverage report --show-missing
python -m coverage json -o "$out/coverage.json"
python -m coverage xml -o "$out/coverage.xml"
python -m pip freeze > "$out/installed.txt"
python -c 'import json,sys; from pathlib import Path; c=json.loads(Path(sys.argv[1]).read_text())["totals"]; print("PORTFOLIO_COVERAGE "+json.dumps({"statements":c["num_statements"],"covered_lines":c["covered_lines"],"branches":c["num_branches"],"covered_branches":c["covered_branches"],"combined_percent":c["percent_covered"]}))' "$out/coverage.json"
