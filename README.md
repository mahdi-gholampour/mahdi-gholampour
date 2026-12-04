# Mohammad Mahdi Gholampour

![Industrial digital transformation — applied AI, information systems and computer vision](assets/overview-hero.svg)

Computer engineering graduate from **Shahrekord University**. My interests center on industrial digital transformation: connecting machine observations to software, traceable data and human decisions.

[**Explore my work**](docs/reviewer-guide.md) · [Industrial case study](docs/inspection-to-incident.md) · [LinkedIn](https://www.linkedin.com/in/mohammad-mahdi-gholampour-89443242a/)

## Selected engineering projects

[Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) · [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) · [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics)

[Connected industrial workflow](docs/inspection-to-incident.md) · [Reproduce the full portfolio](docs/reviewer-guide.md) · [Verified cross-repository run](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47337057808)

### 01 · [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub)

**Industrial information systems | Python · Flask · SQLite**

A local quality-management application that turns inspection records into assigned incidents, auditable decisions and actionable process insights. It includes access control, duplicate prevention, version conflicts and a recovery rehearsal.

<a href="https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/dashboard.jpg"><img src="public-projects/quality-operations-hub/evidence/dashboard.jpg" width="650" alt="Actual Quality Operations Hub dashboard in Chromium, using fictional records"></a>

[**Independent repository & quick start**](https://github.com/mahdi-gholampour/Quality-Operations-Hub) · [Architecture](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/design.md) · [Process insights](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/process-insights.jpg) · [Connected case study](docs/inspection-to-incident.md)

**73 software tests · 9 Chromium scenarios · 90.80% combined coverage** — [standalone verification](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/standalone-verification.json). Fictional local workspace; no factory deployment.

### 02 · [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab)

**Industrial computer vision | Python · NumPy · SciPy · Pillow**

Compare three classical inspection approaches using separate synthetic calibration, test and stress sets. A quality screen distinguishes unusable images from inspectable frames.

<a href="https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/v2-gallery.png"><img src="docs/evidence/reviewer-preview.png" width="650" alt="Actual synthetic execution: no anomaly, flagged surface anomaly, and acquisition failure"></a>

[**Independent repository & experiments**](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) · [Full evaluation and failure analysis](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/README.md) · [Detector code](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/steel_inspection/detector.py)

**37 tests · 96.18% combined coverage** — [standalone verification](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/standalone-verification.json). **98.80% standard vs. 65.90% stress pixel IoU** for robust detrending on the generated V2 benchmark. Two blurred-scratch stress frames were missed. These are controlled synthetic results, not production accuracy.

### 03 · [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics)

**Data processing | Python · JSON · CSV**

Convert fictional detection records into auditable counts, same-product duplicate suppression and review decisions. The output distinguishes image observations from confirmed inventory.

| Input detections | Retained | Products requiring review |
| :---: | :---: | :---: |
| 6 | 4 | 3 |

*Values from the recorded synthetic example, not measured stock.* **29 tests · 99.21% combined coverage** — [standalone verification](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/evidence/standalone-verification.json).

[**Independent repository & quick start**](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) · [Actual JSON result](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/examples/expected-report.json) · [CSV](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/examples/expected-review.csv)

The three public samples are AI-assisted engineering demonstrations with synthetic inputs. They do not establish factory deployment or independent personal proficiency. Detailed limitations and reproduction steps are linked above. The parent repository retains the original integrated sample copies and executable cross-application review; the three independent repositories distribute the same applications, not additional projects. See [verified repository snapshots and integration](docs/portfolio-verification.md#independent-repositories-and-connected-review).

## Technical focus

| Area | Technologies and inspectable evidence |
| --- | --- |
| Information systems | [Python, Flask, SQLite, SQL, state transitions](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/design.md) |
| Computer vision | [NumPy, SciPy, Pillow, calibration and evaluation](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/docs/protocol-v2.md) |
| Data engineering | [JSON/CSV contracts, validation and business rules](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/docs/design.md) |
| Engineering practice | [GitHub Actions, regression tests and reproducibility](docs/portfolio-verification.md) · [Recovery rehearsal](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/recovery-rehearsal.md) |

[![Portfolio engineering quality](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/portfolio-quality.yml/badge.svg?branch=main)](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/portfolio-quality.yml)

## Research & background

- **Education:** B.Sc. Computer Engineering, Shahrekord University · GPA 17.48/20 · top 10% of entering cohort.
- **Research and teaching:** Applied AI research at Shahrekord University; three terms as a teaching assistant.
- **Professional exposure:** workstation and user support at Bank Melli Iran; e-commerce operations at Plus Darou.
- **Academic case studies:** [Facial expression recognition](portfolio/facial-expression-recognition.md) · [IMDb review classification](portfolio/sentiment-analysis.md).

## معرفی کوتاه

فارغ‌التحصیل مهندسی کامپیوتر دانشگاه شهرکردم و به تحول دیجیتال صنعتی، بینایی ماشین و طراحی سیستم‌های اطلاعاتی علاقه دارم؛ با تمرکز بر تبدیل داده به اطلاعات قابل پیگیری و تصمیم‌گیری.

[راهنمای بررسی نمونه‌کارها](docs/reviewer-guide.md) · [LinkedIn](https://www.linkedin.com/in/mohammad-mahdi-gholampour-89443242a/)
