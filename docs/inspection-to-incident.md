# From steel inspection to a quality decision

A detected anomaly creates work for a quality team. The operator needs a record to review, the engineer needs ownership and evidence, and a later reviewer needs to see how the decision was made. This local portfolio sample uses a procedurally generated steel image and fictional users and assets. The two applications are AI-assisted public demonstrations.

| Review step | Evidence |
| --- | --- |
| Inspect an image | [Inspection gallery](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/608b7af196db3d2869bd2918a5fe3394134e3659/evidence/v2-gallery.png) · [Evaluation protocol](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/608b7af196db3d2869bd2918a5fe3394134e3659/docs/protocol-v2.md) · [Example inspection JSON](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/examples/inspection.json) |
| Route an observation to a person | [Dashboard capture](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/evidence/dashboard.jpg) · [Role and state rules](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/docs/design.md) |
| Explain the decision | [Service and event writes](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/quality_hub/service.py) · [SQLite transaction boundary](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/quality_hub/db.py) |
| Reproduce the workflow | [Integration check](../tools/check_integration.py) · [Verification records](portfolio-verification.md) |

## Run the case

For individual application use, see [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) and [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab). The commands below use integrated copies retained in this portfolio; the portfolio CI also runs the connected review against the pinned standalone repositories.

From the repository root with Python 3.12:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r public-projects/steel-surface-inspection-lab/requirements.txt -r public-projects/quality-operations-hub/requirements.txt
python tools/check_integration.py --report outputs/integration/verification.json
```

The check generates a fresh fixture, runs the actual inspection CLI and verifies that the image digest matches the inspection record. The Flask HTTP test client logs in as an operator, imports the JSON twice and checks that both requests refer to one incident. The role check rejects an operator's assignment attempt with HTTP 403. The engineer assigns the incident, then a stale transition using the old record version returns HTTP 409. Valid transitions continue through investigation, resolution and closure. The API response and SQLite audit history must agree, and the original inspection payload must survive unchanged.

The JSON report lists the image digest, acceptance checks and five ordered audit events. The portfolio quality workflow uploads it as an artifact named `inspection-to-incident` for successful integration runs. The linked dashboard is a recorded browser capture; the command uses the in-process HTTP client and temporary SQLite. To explore the interface interactively, use the [local app instructions](https://github.com/mahdi-gholampour/Quality-Operations-Hub).

## Management review

The process does not end at a closed incident. [Process Insights](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/docs/design.md#process-insights) derives the current unassigned queue and historical reopens from the same transactional records. A reviewer can drill down to the actual filtered incident register and export the same population. The objective is traceable prioritization and ownership, not a claim of measured factory savings.

| Decision | Responsibility | Control |
| --- | --- | --- |
| Review an anomaly | Operator / quality engineer | Keep detector evidence and source digest; no automatic product rejection |
| Handle an uninspectable image | Acquisition/quality review | Record an open issue rather than silently pass a blank image |
| Assign and resolve | Engineer | Confirm team, require reason, reject stale version |
| Investigate repeat work | Manager reviewing the recorded queue | Distinct reopened cases versus total ever resolved; no fabricated service target |

The adoption question for a real factory is whether records can be tied to authorized asset/batch identities, accepted quality criteria, operator procedures and an independent validation dataset. Start with a read-only shadow trial and compare false alarms, missed defects and time to review against a human-approved baseline. No such trial is asserted here.

## Recoverability

The [service recovery rehearsal](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/docs/recovery-rehearsal.md) follows the same incident through a consistent SQLite copy, verifies the retained event chain, demonstrates the gap for a later source update and exercises authenticated continuation on the recovered copy. This is a local service-resilience exercise with no measured real-world service objective.

## Scope

The lab exercises traceability, role enforcement and state changes on generated data. The detector's evaluation is synthetic and provides no estimate of production accuracy. The audit trail covers application writes, and the design notes explain the database administrator boundary. The demo has no factory connection or production authentication. Model advice can suggest a team; an engineer confirms assignment.
