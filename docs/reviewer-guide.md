# Review the portfolio

[Profile](../README.md) · [Original project case studies](../portfolio/README.md) · [Public samples](../public-projects/README.md) · [Verification](portfolio-verification.md)

## Review the three independent decision products

| Product | Evidence without installing | Engineering trail |
| --- | --- | --- |
| [Production Order Reconciliation](https://github.com/mahdi-gholampour/Production-Order-Reconciliation) | [Synthetic A/B settlement workflow](https://github.com/mahdi-gholampour/Production-Order-Reconciliation#from-import-to-settlement) | [Contracts and source lineage](https://github.com/mahdi-gholampour/Production-Order-Reconciliation/blob/56cadd12e586b552c016e83e0413dd7ec66f51f2/docs/contracts.md) |
| [Steel FP&A Workbench](https://github.com/mahdi-gholampour/Steel-FPA-Workbench) | [Synthetic credit scenarios and cash floor](https://github.com/mahdi-gholampour/Steel-FPA-Workbench#which-terms-clear-the-cash-floor) | [Worked reconciliation and verification](https://github.com/mahdi-gholampour/Steel-FPA-Workbench/blob/2d33843c3695caf9761c2af5c137b9d3cdeb81b3/docs/verification.md) |
| [Enterprise Document Review](https://github.com/mahdi-gholampour/Enterprise-Document-Review) | [Fictional certificate to approved JSON](https://github.com/mahdi-gholampour/Enterprise-Document-Review#from-page-evidence-to-approved-json) | [Architecture](https://github.com/mahdi-gholampour/Enterprise-Document-Review/blob/3980f866486bd3e796f3a4b60486945f31bf4fb9/docs/architecture.md) · [Acceptance](https://github.com/mahdi-gholampour/Enterprise-Document-Review/blob/3980f866486bd3e796f3a4b60486945f31bf4fb9/docs/acceptance.md) |

Use each repository's own source, fixtures and verification steps. The [PDF Router structural release](https://github.com/mahdi-gholampour/Enterprise-Document-Review/releases/tag/router-structural-v7.4.0) is a separate research snapshot for routing and page geometry.

## 30-second overview

For research and earlier academic/software work, start with the [complete project directory](../portfolio/README.md). The remaining sections cover the connected inspection-to-incident review and separate retail and telemetry evidence.

The portfolio explores a common industrial digitalization problem: turning a machine observation into a traceable, human-owned operational decision. The public steel lab and quality workflow are connected through a versioned JSON record; the retail analytics sample demonstrates the same discipline with a different business process. All three are local AI-assisted demonstrations with synthetic inputs.

## Inspect without installing

| Independent repository | Start here | Verification |
| --- | --- | --- |
| [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) | [Case study](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/case-study.md) | [73 tests, 9 browser scenarios](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/standalone-verification.json) |
| [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) | [Case study](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/docs/case-study.md) | [37 tests, two benchmarks](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/standalone-verification.json) |
| [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) | [Case study](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/docs/case-study.md) | [29 tests, JSON/CSV outputs](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/evidence/standalone-verification.json) |

All three also remain as integrated snapshots below for a single-checkout reproduction. The portfolio CI separately checks pinned independent repository snapshots and exercises the connected review with their source. [Actual cross-repository execution](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47337057808) · [Recorded artifact comparison](evidence/connected-standalone-baseline.json).

[![Three actual synthetic inspection outcomes](evidence/reviewer-preview.png)](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47236693570)

Recorded from [successful CI run 47236693570](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47236693570) at commit `3ca3e988a964a85f909da42bd8340dbb8dcc3967`. Preview SHA-256: `462e2b98986494ecb99500ba3b037ea5d4ec60055b7a78f88c3e419868d3afe3`. The fixed image is an historical capture; reproduce the report to see current results.

- [Actual quality-dashboard capture](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/dashboard.jpg) · [Process insights desktop](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/process-insights.jpg) · [Mobile](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/process-mobile.jpg)
- [Recorded steel inspection evaluation and failure analysis](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/README.md)
- [Inspection-to-incident walkthrough](inspection-to-incident.md)
- [Retail JSON output](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/examples/expected-report.json)

## Reproduce the connected review

From a clean checkout with Python 3.12:

```bash
python3.12 -m venv .venv-review
source .venv-review/bin/activate
python -m pip install --no-deps -r public-projects/steel-surface-inspection-lab/requirements.txt -r public-projects/quality-operations-hub/requirements.txt
python -m pip check
python tools/review_portfolio.py --output outputs/review
```

Open `outputs/review/review.html` in a browser. It is an offline report of actual software execution, not a hosted application. The folder contains the exact generated input, synthetic truth, detector output, masks and overlay, traceable integration results, retail JSON and CSV, and a SHA-256 manifest. The same command runs in [Portfolio engineering quality](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/portfolio-quality.yml); download the successful run's `inspection-to-incident` artifact (GitHub sign-in may be required).

The integration checks distinguish a non-flagged image (no incident), a flagged anomaly (human-reviewed lifecycle) and an uninspectable image (open image-quality review). The three sample cases exercise behavior, not a statistically representative evaluation.

## Technical review

The connected bundle also includes a fictional [service recovery rehearsal](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/recovery-rehearsal.md): point-in-time snapshot, integrity checks, restored access and an authorized transition. It exports only aggregate JSON.

| What to inspect | Evidence |
| --- | --- |
| Inspection scoring and quality guard | [Detector](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/steel_inspection/detector.py) |
| Structured record import and validation | [Input contract](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/quality_hub/contracts.py) |
| Transactional workflow and audit trail | [Service](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/quality_hub/service.py) |
| Data validation and business logic | [Analytics core](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/inventory_analytics/core.py) |
| Cross-application acceptance checks | [Integration script](../tools/check_integration.py) |
| Reproduction, reports and limits | [Engineering standard](engineering-standard.md) |

## Scope

The connected review uses synthetic inputs and demonstrates software and workflow behavior. It has no connection to plant equipment or live systems. The examples deliberately leave decisions with a human reviewer. Independent owner proficiency and distribution rights are separate questions.
