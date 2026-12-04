# Review the portfolio

[Profile](../README.md) · [Public samples](../public-projects/README.md) · [Verification](portfolio-verification.md)

## 30-second overview

The portfolio explores a common industrial digitalization problem: turning a machine observation into a traceable, human-owned operational decision. The public steel lab and quality workflow are connected through a versioned JSON record; the retail analytics sample demonstrates the same discipline with a different business process. All three are local AI-assisted demonstrations with synthetic inputs.

## Inspect without installing

[Quality Operations Hub — independent repository](https://github.com/mahdi-gholampour/Quality-Operations-Hub) · [Standalone evidence](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/evidence/standalone-verification.json). The local copy below is retained for reproducing the connected portfolio workflow from a single checkout.

[![Three actual synthetic inspection outcomes](evidence/reviewer-preview.png)](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47236693570)

Recorded from [successful CI run 47236693570](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47236693570) at commit `3ca3e988a964a85f909da42bd8340dbb8dcc3967`. Preview SHA-256: `462e2b98986494ecb99500ba3b037ea5d4ec60055b7a78f88c3e419868d3afe3`. The fixed image is an historical capture; reproduce the report to see current results.

- [Actual quality-dashboard capture](../public-projects/quality-operations-hub/evidence/dashboard.jpg) · [Process insights desktop](../public-projects/quality-operations-hub/evidence/process-insights.jpg) · [Mobile](../public-projects/quality-operations-hub/evidence/process-mobile.jpg)
- [Recorded steel inspection evaluation and failure analysis](../public-projects/steel-surface-inspection-lab/evidence/README.md)
- [Inspection-to-incident walkthrough](inspection-to-incident.md)
- [Retail JSON output](../public-projects/retail-observation-analytics/examples/expected-report.json)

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

The connected bundle also includes a fictional [service recovery rehearsal](../public-projects/quality-operations-hub/docs/recovery-rehearsal.md): point-in-time snapshot, integrity checks, restored access and an authorized transition. It exports only aggregate JSON.

| What to inspect | Evidence |
| --- | --- |
| Inspection scoring and quality guard | [Detector](../public-projects/steel-surface-inspection-lab/steel_inspection/detector.py) |
| Structured record import and validation | [Input contract](../public-projects/quality-operations-hub/quality_hub/contracts.py) |
| Transactional workflow and audit trail | [Service](../public-projects/quality-operations-hub/quality_hub/service.py) |
| Data validation and business logic | [Analytics core](../public-projects/retail-observation-analytics/inventory_analytics/core.py) |
| Cross-application acceptance checks | [Integration script](../tools/check_integration.py) |
| Reproduction, reports and limits | [Engineering standard](engineering-standard.md) |

## Scope

No trained industrial detector, factory dataset, original research source, equipment connection, PLC/MES integration, production security or realized operational ROI is demonstrated. The examples deliberately leave decisions with a human reviewer. Independent owner proficiency and distribution rights are separate questions.
