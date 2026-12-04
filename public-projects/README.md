# Public engineering samples

Four runnable engineering demonstrations using generated or fictional inputs. The original research repositories remain private.

| Independent repository | What to inspect | Recorded independent verification |
| --- | --- | --- |
| [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) | Industrial information systems, auditable lifecycle, process insights, local recovery | [73 tests and 9 Chromium scenarios](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/standalone-verification.json) · [Latest checked CI](https://github.com/mahdi-gholampour/Quality-Operations-Hub/actions/runs/47337537627) |
| [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) | Calibration, anomaly localization, stress tests, traceable advisory records | [37 tests and both benchmarks](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/standalone-verification.json) · [Latest checked CI](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/actions/runs/47337564558) |
| [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) | Input contracts, IoU filtering, decision audit and review JSON/CSV | [29 tests and fixture checks](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/evidence/standalone-verification.json) · [Latest checked CI](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/actions/runs/47337634131) |

## Production telemetry and shift analytics

[Production Telemetry Lab](production-telemetry-lab/README.md) is a new local learning project within this repository. A read-only Modbus/TCP loopback simulator supplies cumulative machine registers to a SQLite historian. The report computes shift factors only when data is complete, and shows why a missing interval prevents a KPI. [Register map](production-telemetry-lab/docs/design.md) · [Actual verification](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47346752520). It is not a real PLC integration.

## Integrated copies for reproducibility

[Quality](quality-operations-hub/README.md) · [Steel](steel-surface-inspection-lab/README.md) · [Retail](retail-observation-analytics/README.md). These are the same applications, not extra projects. The portfolio retains them for offline single-checkout reproduction. Its CI also verifies code and fixture parity with pinned independent snapshots and runs the connected review using those independent checkouts.

[Connected workflow](../docs/inspection-to-incident.md) · [Verification](../docs/portfolio-verification.md) · [Back to profile](../README.md) · [Evidence and access policy](../portfolio/evidence-and-access.md)
