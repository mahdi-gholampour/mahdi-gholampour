# Public portfolio engineering verification

[Profile](../README.md) · [Project directory](../public-projects/README.md) · [Engineering standard](engineering-standard.md)

This page describes verified public sample software, not the original restricted research or the project owner's individual proficiency. The three samples were developed with AI assistance, and every example is fictional or procedurally generated.

## Independent repositories and connected review

All three standalone repositories are public distributions of the existing synthetic samples. No original restricted research has been distributed.

| Repository | Pinned independently verified snapshot | Recorded tests / combined coverage | Latest checked standalone CI |
| --- | --- | --- | --- |
| [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) | [8d9bfb7](https://github.com/mahdi-gholampour/Quality-Operations-Hub/commit/8d9bfb7f7c23987f38c126962c3af861c8041c31) | [73 / 90.80%, nine browser checks](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/standalone-verification.json) | [Success](https://github.com/mahdi-gholampour/Quality-Operations-Hub/actions/runs/47337537627) |
| [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) | [e38a24b](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/commit/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2) | [37 / 96.18%, two benchmark regressions](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/standalone-verification.json) | [Success](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/actions/runs/47337564558) |
| [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) | [0c30704](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/commit/0c30704c97a9beee235e1627fd932907a9c6efde) | [29 / 99.21%, JSON and CSV fixtures](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/evidence/standalone-verification.json) | [Success](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/actions/runs/47337634131) |

[Snapshot manifest](evidence/standalone-snapshots.json) · [Parity checker](../tools/check_standalone_snapshots.py) · [Integration workflow](../.github/workflows/portfolio-quality.yml). The parent CI checks the pinned checkouts against the integrated copies for the explicit application/test/runtime-manifest and fixture scope, then generates the actual review bundle from the independent checkouts. Documentation, repository-specific workflows and historical images are outside that parity scope. Future main-branch changes are not covered until the pins are reviewed and updated. This is separate from factory validation and personal proficiency.

### Recorded cross-repository execution

[Run 47337057808](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47337057808) on parent commit `c7db8871e65dd7067f22ff9fab184eb99ce8c56f` passed all six jobs. The independent job compared 61 runtime/test/fixture files and reproduced the complete review from three pinned public checkouts. Both downloaded review artifacts contained 23 manifest entries: all SHA-256 digests verified; 22 files were byte-identical and only the recorded sample source commits differed in the remaining JSON file. The result payloads for inspection, workflow, recovery and retail matched. [Structured baseline](evidence/connected-standalone-baseline.json). It records the exact earlier pins; current pins above are the subsequent documentation-only revisions, not a relabeling of historical output.

## Independent Quality Operations Hub

The public [standalone repository](https://github.com/mahdi-gholampour/Quality-Operations-Hub) was imported from the maintained integrated copy and independently verified on Python 3.12 and 3.13: 73 tests per environment, 90.80% combined coverage, nine Chromium scenarios, routing reference reproduction and local recovery exercise. [Actual first run](https://github.com/mahdi-gholampour/Quality-Operations-Hub/actions/runs/47329215560) · [Structured result](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/standalone-verification.json). The documentation/evidence commit also passed [its own CI](https://github.com/mahdi-gholampour/Quality-Operations-Hub/actions/runs/47337537627). The integrated parent copies are retained for the cross-application case; independent verification is not another distinct project.

## Verified baseline

[Portfolio quality run](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47214535774) · [Tested source snapshot](https://github.com/mahdi-gholampour/mahdi-gholampour/commit/01c7b385cad3c8ef22e3090432e7a49fb3f50c12) · [Machine-readable baseline](evidence/quality-baseline.json)

| Application | Tests | Combined coverage | Statement coverage | Branch coverage | Regression floor |
|---|---:|---:|---:|---:|---:|
| Retail observation | 29/29 | 99.21% | 190/191 | 61/62 | 98% |
| Steel inspection | 37/37 | 96.18% | 397/407 | 106/116 | 95% |
| Quality operations | 63/63 | 91.47% | 605/648 | 167/196 | 90% |

All three applications passed correctness-focused Ruff checks (syntax/error and undefined-name rules), dependency consistency and software tests. The coverage denominator is maintained application statements plus branch destinations; the measurement includes subprocess CLI tests, and the steel sample additionally runs both full benchmarks. Browser, OS libraries and external dependencies are not included. These are not model-accuracy percentages. The regression floors were chosen after measuring this baseline, not represented as historical requirements.

Individual project checks:

- [Retail CLI tests and exact JSON/CSV fixture comparison](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47213708249).
- [Steel 37 tests on Python 3.12 and 3.13, both full protocols and reference regressions](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47214535501).
- [Quality application tests on two Python versions and seven real Chromium scenarios](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47213708219). [Actual screenshots](../public-projects/quality-operations-hub/evidence/README.md).

## Latest confirmed pre-hardening verification

[Commit 1aaa739](https://github.com/mahdi-gholampour/mahdi-gholampour/commit/1aaa739345f1097189440dd5cf5e875cf3b445a2) · [Run 47232739918](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47232739918). All five jobs completed successfully. The three coverage values and 129 test counts matched the baseline. The integration additionally returned HTTP 409 for a stale-version transition; 176 relative target paths and five image hashes passed. The ten pinned public runtime distributions had no reported advisory in that run. This snapshot precedes the clean-environment installation and bounded history-check enhancements described in the engineering standard.

## Confirmed process-insights snapshot — 2026-12-04

[Commit 3e0f548](https://github.com/mahdi-gholampour/mahdi-gholampour/commit/3e0f548a1defa5b2d368d6ffc10504268262cd3e) · [Portfolio quality](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47237455014) · [Browser and Python 3.12/3.13](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47237455094). All eight jobs succeeded. Retail 29 tests / 99.21% combined coverage; steel 37 / 96.18%; quality 66 / 91.66%. Eight Chromium scenarios passed. The clean, scratch and acquisition-failure cases were executed, and the fresh preview hash matched the committed historical preview. 191 local references resolved. The runtime dependency audit reported no known advisories among ten distributions in that run. The limited HEAD-reachable scan found zero matches in 236 UTF-8 blobs; seven binary blobs were excluded. These figures apply to that source snapshot, not subsequent changes.

## Confirmed drilldown and interface snapshot

[Commit 6fb0cee](https://github.com/mahdi-gholampour/mahdi-gholampour/commit/6fb0cee0c89d5c4a4fccf75e97f7b2b55d699fa3) · [Portfolio quality](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47311256523) · [Quality application](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47311256534). Both workflows succeeded. The public integration reproduced all three inspection decisions. Quality application: 68 tests, 91.96% combined coverage; nine Chromium scenarios including drilldown, CSV and mobile process view. Six recorded image hashes and 192 local links passed. [Actual process view](../public-projects/quality-operations-hub/evidence/process-insights.jpg) · [Mobile](../public-projects/quality-operations-hub/evidence/process-mobile.jpg). These are historical source-specific results.

## Fresh cross-sample integration

The [integration script](../tools/check_integration.py) produces a different synthetic image than the previously committed example, runs the actual steel inspection CLI, and sends the generated JSON to the quality application over Flask's authenticated HTTP test-client boundary.

| Observation | Verified result |
|---|---|
| Generated sample | `test-v2-scratch-0001` |
| Flagged pixels / regions | 80 / 1 |
| Incident creation | Record 11 in isolated seeded database |
| Duplicate import | No extra record |
| Operator assignment attempt | HTTP 403 |
| Engineer-confirmed team | quality |
| Final lifecycle state | closed |
| Version / audit events | 5 / 5 |
| Stored normalized evidence matches source | Yes |

This check exercises an actual cross-application data contract, not simply two screenshots or a copied fixture. It runs locally on generated data, not through a factory network.

## Dependency and integrity checks

The [initial dependency audit](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47213708267) detected 42 advisory records for Pillow 12.3.0. The reported fix version was 13.0.0; the runtime pin was updated, decoder restricted to PNG, and the test suite expanded. The [subsequent audit](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47214535774) reported **no known vulnerabilities in the ten pinned public runtime distributions** at the time of the scan. [Initial advisory record](evidence/dependency-audit-initial.json) · [Final audit summary](evidence/quality-baseline.json).

This is not a vulnerability-free guarantee, source-code security assessment, review of private research environments, or audit of browser/OS/test-tool dependencies. The private code remains restricted and historical environments need separate dependency review before real use.

The [evidence checker](../tools/check_public_evidence.py) validates five recorded image SHA-256 digests, exact byte identity of the public example imported into Quality Operations Hub, local Markdown target paths and a bounded list of forbidden public asset extensions. In the baseline, 132 local target paths were checked with zero broken paths. This does not inspect remote links, heading anchors or all Git history for secrets.

## Reproduction and remaining boundaries

See [engineering standard](engineering-standard.md) for clean-environment commands. Each public runtime manifest is version-pinned; no external runtime dependencies are needed for retail. Source snapshots and run IDs make review reproducible. No GitHub Release, signed tag, public license, production deployment or independent security audit is asserted. Branch-protection policy is not implied by the presence of workflows.

The public case studies and samples distinguish software behavior, generated evaluation and restricted original research. The owner should be able to reproduce and explain the design decisions personally before presenting them as their own skills.
