# Portfolio engineering standard

This is a reviewable portfolio, not a production software distribution. The three public samples are independently authored AI-assisted extensions with fictional inputs. The original research repositories remain private.

## Reviewer contract

- Inspect the source, explicit problem boundary, architecture, run commands, deterministic examples, test suites and recorded evidence.
- Distinguish application tests from model evaluation; generated fixtures from real data; historical evidence from freshly executed checks; and independent portfolio extensions from original contributions.
- Reproduce in a clean Python environment. Application dependencies are pinned per public sample (retail has no external runtime dependencies). The browser package and greenlet version are pinned; browser binaries and OS packages are managed by Playwright and its runner. The shared CI creates clean virtual environments, installs only explicitly pinned packages (`--no-deps`), runs `pip check` to check the resolved dependency closure, and uploads pip installation reports with package download hashes where provided by pip. Browser installation uses the same closure check. These reports record the executed environment; this is version-pinned, not a universal hash-locked environment.
- Changes to code or reference metrics must pass the relevant project CI. The portfolio quality workflow adds correctness-focused Ruff checks, line/branch coverage reports, dependency consistency and evidence hashes. Coverage measures maintained application packages in the test parent and Python CLI subprocesses via a temporary startup hook and combined parallel data; the steel measurement additionally includes both complete benchmark protocols. Browser execution is separate. Coverage is a diagnostic, not model accuracy. The measured baseline sets regression floors of 98% (retail), 95% (steel) and 90% (quality) for combined statement/branch coverage; changes must retain these floors or explicitly revise the reviewed test policy.
- Review dependency audit findings before deployment. An audit queries an advisory database at execution time and cannot certify absence of vulnerabilities.
- A fresh integration check produces a new simulated steel frame, calls the actual inspection CLI and imports the resulting JSON into the quality hub via authenticated HTTP test-client requests. It tests idempotence, role rejection, confirmed assignment, lifecycle, evidence persistence and audit history.

[Recorded verification, coverage and dependency remediation](portfolio-verification.md).

## Independent repositories and integration snapshots

The three public standalone projects are linked in the [project directory](../public-projects/README.md). The connected review also runs against exact independent commit checkouts in CI. The [snapshot manifest](evidence/standalone-snapshots.json) records the source revisions and comparison scope. The parity checker compares tracked path sets and bytes, refuses unexpected revisions and symlinks, and reports aggregate counts. Repository-specific documentation and historical image provenance are intentionally separate. To advance a standalone revision, review its CI, synchronize the integrated runtime/fixture scope, update the manifest and the pinned checkout refs together, and run the connected review again. This is a pinned-snapshot check, not automatic synchronization with moving main branches.

## Reproduction

From the repository root, create a fresh virtual environment for each sample:

```bash
python3.12 -m venv .venv-retail
source .venv-retail/bin/activate
bash tools/verify_sample.sh retail
deactivate
```

Repeat with distinct environments and `steel` or `quality`. QA outputs are written under ignored `outputs/qa/`. To reproduce the cross-sample check, use a fresh environment and install the two runtime manifests:

```bash
python -m pip install -r public-projects/steel-surface-inspection-lab/requirements.txt -r public-projects/quality-operations-hub/requirements.txt
python tools/check_integration.py
python tools/check_public_evidence.py
```

Project-specific READMEs describe full benchmark and browser execution. The evidence checker validates local Markdown target paths and exact SHA-256 values of five public generated images; it does not fetch external websites or validate heading anchors. The separate public history check scans reachable UTF-8 Git blobs for selected credential patterns and representative sensitive file paths without printing matches. It does not scan images, oversized blobs, all refs, or establish legal disclosure rights.

## Disclosure and rights

No private research code, customer data or credentials belong in the public sample tree. Public visibility permits inspection, not an automatically granted open-source license. Do not copy third-party assets or choose a distribution license without confirming rights. No public factory hosting or automated operational decisions.
