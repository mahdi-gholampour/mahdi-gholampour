# Production Telemetry Lab

**From machine registers to a manufacturing shift report.**

A new, local Industry 4.0 learning project: a fictional production line publishes cumulative counts, state and quality flags as Modbus/TCP input registers. A read-only loopback client collects the interval snapshots, stores them in SQLite, validates continuity and computes OEE and time-equivalent losses.

The important design decision is to **withhold KPIs when telemetry is incomplete or contradictory**, rather than silently filling gaps. A second scenario deliberately omits one minute of data to demonstrate that boundary.

## Run it

Python 3.11+; the application needs only the standard library. Run from this directory:

```bash
python -m telemetry_lab --output outputs/complete
python -m telemetry_lab --scenario missing --output outputs/missing
python -m unittest discover -s tests -v
```

Open `outputs/complete/dashboard.html` and `outputs/missing/dashboard.html` locally. The commands create independent output folders containing the SQLite database, JSON shift report, raw interval CSV, responsive HTML and SHA-256 manifest. The database is generated, not committed. The simulation is accelerated, not a real-time throughput measurement.

## See the shift report

![Actual desktop report from the complete simulated shift](evidence/complete-1280.png)

[Mobile report](evidence/complete-390.png) · [Report with one missing interval: KPIs withheld](evidence/missing-1280.png) · [Capture provenance](evidence/browser-provenance.json)

These are actual Chromium captures of generated HTML, not fabricated factory screenshots.

## Recorded execution

[Successful run](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47346752520) verified 17 tests on Python 3.11, 3.12 and 3.13, both simulated shift scenarios and desktop/mobile Chromium render checks. The complete shift contained 30/30 intervals, 555 parts (551 good, four rejected), one deduplicated replay and 68.02% OEE. The second scenario intentionally omits interval 12: 29/30 received, no KPI. These are outputs of the fictional simulator, not actual plant measurements.

## The engineering path

```mermaid
flowchart LR
  A[Fictional shift simulator] --> B[Modbus TCP FC04 on loopback]
  B --> C[Validate response and decode registers]
  C --> D[SQLite interval historian]
  D --> E{Complete trustworthy shift?}
  E -->|Yes| F[OEE factors and loss analysis]
  E -->|No| G[Withhold KPIs]
  F --> H[HTML and machine-readable report]
  G --> H
```

[Register map and metric definitions](docs/design.md) · [Protocol source](telemetry_lab/protocol.py) · [Historian and loss calculation](telemetry_lab/shift.py) · [Tests](tests/test_telemetry.py)

The complete run covers 30 one-minute intervals; an identical retry is deduplicated. A missing interval, poor quality flag, counter reset, conflicting retry or impossible throughput cannot silently become a valid KPI. The protocol is a narrowly scoped educational implementation of read-input-registers FC04, not a general PLC driver.

## Scope and next qualification

This is a newly developed portfolio lab with AI-assisted implementation and fictional inputs, not evidence of prior employment or real factory connectivity. It binds to loopback only, implements no protocol writes and never connects to arbitrary plant devices. Real use would require an approved industrial driver, authorized read-only access, clock/shift management, network segmentation, security review, real device and counter semantics, and measured validation. No OEE improvement, production savings, equipment control, OPC UA integration or industrial deployment is claimed.

[Back to portfolio](../../README.md)
