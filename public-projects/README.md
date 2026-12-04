# Public engineering samples

Three runnable, AI-assisted engineering demonstrations using generated or fictional inputs. The original research repositories remain private.

| Independent repository | What to inspect | Recorded independent verification |
| --- | --- | --- |
| [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) | Industrial information systems, auditable lifecycle, process insights, local recovery | [73 tests and 9 Chromium scenarios](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/evidence/standalone-verification.json) · [Latest checked CI](https://github.com/mahdi-gholampour/Quality-Operations-Hub/actions/runs/47330669225) |
| [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) | Calibration, anomaly localization, stress tests, traceable advisory records | [37 tests and both benchmarks](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/608b7af196db3d2869bd2918a5fe3394134e3659/evidence/standalone-verification.json) · [Latest checked CI](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/actions/runs/47335081816) |
| [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) | Input contracts, IoU filtering, decision audit and review JSON/CSV | [29 tests and fixture checks](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/3f6ef2a5664fde9dc0d3c014be6643757715cf8d/evidence/standalone-verification.json) · [Latest checked CI](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/actions/runs/47335108313) |

## Integrated copies for reproducibility

[Quality](quality-operations-hub/README.md) · [Steel](steel-surface-inspection-lab/README.md) · [Retail](retail-observation-analytics/README.md). These are the same applications, not extra projects. The portfolio retains them for offline single-checkout reproduction. Its CI also verifies code and fixture parity with pinned independent snapshots and runs the connected review using those independent checkouts.

[Connected workflow](../docs/inspection-to-incident.md) · [Verification](../docs/portfolio-verification.md) · [Back to profile](../README.md) · [Evidence and access policy](../portfolio/evidence-and-access.md)
