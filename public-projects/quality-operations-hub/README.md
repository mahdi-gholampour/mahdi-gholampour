# Quality Operations Hub

[![Quality operations CI](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/quality-operations.yml/badge.svg?branch=main)](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/quality-operations.yml)

**Public engineering sample · Industrial information systems · Applied AI · Python / Flask / SQLite**

A local quality-incident management system that connects inspection evidence to a human-reviewed organizational workflow. Register observations, import an actual public steel-lab advisory record, assign responsibility, investigate, resolve and close incidents, then inspect the audit history and export filtered information.

This is a new AI-assisted engineering extension for the portfolio. All accounts, assets and batches are fictional. No original private industrial code, data, weights, images or customer records are included.

**Recorded baseline: 63/63 tests on Python 3.12 and 3.13 · 7 real Chromium workflow checks · 3 relational entities · 2 role levels · 2 fixed routing evaluation suites**

[Actual UI evidence](evidence/README.md) · [Verified CI](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47211941008) · [Design / ERD](docs/design.md) · [Service source](quality_hub/service.py) · [Tests](tests)

![Actual dashboard screenshot captured during the verified browser run](evidence/dashboard.jpg)

*Actual server-rendered UI, with fictional seed records. Dashboard metrics are calculated from SQLite, not hardcoded presentation values.*

[Inspection detail, AI advice and audit history](evidence/incident.jpg) · [Mobile screenshot](evidence/mobile.jpg)

## Walk through one incident

[Follow the generated image through inspection, HTTP import and audited closure](../../docs/inspection-to-incident.md).

Use an operator account to record a fictional observation. Open its detail page to see the initial event and routing suggestion. Switch to an engineer account, assign responsibility, investigate and record a reason for resolution. The history shows who changed the record and when. A final verification reason accompanies closure.

[Follow the transaction](quality_hub/service.py) · [Inspect permitted state changes](docs/design.md)

## Capabilities

- Role-based local demonstration accounts (operator and engineer); generated credentials and hashed passwords.
- SQLite relational storage, foreign keys, explicit transactions, append-only event history and optimistic version checks.
- Strict import contract for the public [steel inspection lab](../steel-surface-inspection-lab/README.md), normalized record digest, idempotent import and context conflict rejection.
- Human-owned lifecycle; machine-learning routing suggests one of four teams or abstains without assigning responsibility.
- Responsive, server-rendered dashboard, incident forms, evidence detail, search, filters, pagination, filtered CSV and authenticated JSON.
- Separate model training/evaluation fixtures; domain, HTTP, CLI and browser verification.
- Read-only process insights: current unassigned backlog, active/high-priority counts by area and a distinct-case reopened cohort derived from audit events. Navigate directly to the matching incident register and filtered CSV. Authenticated HTML and JSON; zero denominators are not presented as zero rates.

## Quick start

Python 3.12 or 3.13. From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p outputs
python -m quality_hub init --db outputs/demo.sqlite3
python -m quality_hub serve --db outputs/demo.sqlite3
```

Open **http://127.0.0.1:8000** in a browser. Initialization prints two new random local account passwords. Do not share them. Use the operator account to record an incident or import a file, and the engineer account to assign and move incidents through the lifecycle. Initialization refuses to overwrite an existing database; choose a fresh path for a clean run. Windows users can activate the environment using its Scripts directory.

The development server binds only to loopback. No paid API, cloud model, GPU, external database or network service is needed after dependency installation. Do not expose this demo over the network or enter real operational data.

### Try the integration

The seed database already contains the incident imported from [examples/inspection.json](examples/inspection.json), copied unchanged from the public steel-lab evidence. Import it again with area **inspection**, asset **CAM-03**, batch **DEMO-2609**: the existing record is returned. Different context for the same normalized source is rejected. New valid review reports can be imported for fictional contexts; no-anomaly frames are not registered as incidents.

## Service recoverability

[Recovery rehearsal](docs/recovery-rehearsal.md) exercises a SQLite point-in-time copy, event integrity, restored authentication and continued workflow on a separate fictional database. It exposes the later-event gap rather than claiming zero loss or measured RPO/RTO.

## Architecture

```mermaid
flowchart LR
    A[Operator / engineer] --> W[Flask UI]
    B[Public inspection JSON] --> V[Strict contract]
    W --> V
    V --> S[Domain service]
    M[Synthetic text training] --> N[Advisory text classifier]
    N --> S
    S --> T[SQLite transaction]
    T --> I[Incident record]
    T --> E[Audit event]
    I --> D[Dashboard / JSON / CSV]
    E --> D
```

The AI model never assigns teams, changes statuses, authorizes product release or controls equipment. Only engineers may assign or transition. Operators can create, import and read. All authorized local users can read the entire fictional workspace.

## Recorded validation

| Routing suite | Labeled notes | Correct suggestions | Labeled abstained | Expected-abstention notes | Unexpected suggestions |
|---|---:|---:|---:|---:|---:|
| Basic | 24 | 24 | 0 | 8 | 0 |
| Challenge | 16 | 8 | 8 | 4 | 1 |

The challenge suite was introduced after the basic run to expose vocabulary shift; the training and thresholds remained unchanged. Among labeled notes, coverage fell to 50%. All eight suggestions for labeled challenge notes matched their labels, but one ambiguous challenge note also received an unwanted suggestion. This is a toy, hand-authored English experiment, not evidence of factory-language accuracy. [Full evaluation and failure analysis](evidence/README.md).

## Verification

```bash
python -m unittest discover -s tests -v
python -m quality_hub evaluate-routing --output outputs/routing.json
python -m quality_hub evaluate-routing --suite challenge --output outputs/routing-challenge.json
python tools/check_routing.py outputs/routing.json evidence/routing-reference.json
python -m pip install -r requirements-browser.txt
python -m playwright install chromium
PYTHONPATH=. python tools/browser_check.py outputs/browser
```

Use new output paths. The browser check starts its own isolated local server and database, drives the actual interface, and captures screenshots. On a fresh Linux environment Playwright may need its documented OS dependencies. Browser checks do not require a separate running server. The fixed, hand-written English notes are a toy evaluation, not validation of routing accuracy on factory or Persian text.

[Design and data model](docs/design.md) · [Validation protocol](docs/verification.md) · [Recorded results and screenshots](evidence/README.md) · [Public project index](../README.md)
