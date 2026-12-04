# Mohammad Mahdi Gholampour

![Industrial digital transformation — applied AI, information systems and computer vision](assets/overview-hero.svg)

Computer engineering graduate from **Shahrekord University** (GPA 17.48/20, top 10% of entering cohort). My background brings together applied AI research, computer vision, data processing and business information systems. I'm particularly interested in industrial digital transformation — making technical observations useful in operational workflows.

[**Project portfolio**](portfolio/README.md) · [Runnable projects](public-projects/README.md) · [Engineering reviewer guide](docs/reviewer-guide.md) · [LinkedIn](https://www.linkedin.com/in/mohammad-mahdi-gholampour-89443242a/)

## Industrial research & document intelligence

My research interests and projects address inspection, data quality and traceable information ingestion. The original research remains restricted; these public case studies explain the problem, approach and qualification boundaries.

| Project | Focus | Public evidence |
| --- | --- | --- |
| [**Steel Surface Defect Detection**](portfolio/steel-surface-defect-detection.md) | Visual inspection, localized defects, operator review | [Separate public inspection lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) |
| [**Tinplate Print Quality Inspection**](portfolio/tinplate-print-inspection.md) | Reference-image comparison, color differences, alignment and acquisition effects | [Research case study](portfolio/tinplate-print-inspection.md) |
| [**Intelligent Document Processing & RAG**](portfolio/document-intelligence-rag.md) | Persian/English PDFs, document profiling, extraction routing, traceability | [Research case study](portfolio/document-intelligence-rag.md) |

## Applied AI & software projects

| Project | What the original work explores |
| --- | --- |
| [Real-Time Facial Expression Recognition](portfolio/facial-expression-recognition.md) | Local video inference, face tracking and stable expression labels; undergraduate capstone |
| [Smart Retail Inventory Intelligence](portfolio/smart-retail-inventory.md) | YOLOv8 data preparation, product observations and inventory review |
| [Persian AI Translator Bot](portfolio/persian-ai-translator.md) | Asynchronous messaging, translation and speech transcription |
| [Pharmacy E-Commerce System](portfolio/pharmacy-ecommerce.md) | PHP/MySQL catalog, cart, order and administrative workflows |
| [IMDb Sentiment Analysis](portfolio/sentiment-analysis.md) & [Text Classification](portfolio/text-classification.md) | Review collection and preprocessing, TF-IDF, classifier and ensemble comparisons on a shared corpus |
| [Flower Detection & Counting](portfolio/flower-detection-counting.md) | Image upload, hosted vision inference, bounding-box overlays and counts |

[**Browse all project case studies and evidence →**](portfolio/README.md)

## Runnable public engineering work

Four runnable engineering examples let a reviewer explore operational software, computer vision, data validation and industrial telemetry without restricted research assets.

### [Production Telemetry Lab](public-projects/production-telemetry-lab/README.md)

**Industry 4.0 learning project · Modbus/TCP / SQLite / Python**

From simulated machine registers to a manufacturing shift report. The lab reads local input registers, validates cumulative counters and continuity, and produces OEE, a shift timeline and a loss breakdown. Missing telemetry withholds KPIs rather than inventing a value.

<a href="public-projects/production-telemetry-lab/evidence/complete-1280.png"><img src="public-projects/production-telemetry-lab/evidence/complete-1280.png" width="650" alt="Actual rendered simulated production shift dashboard showing OEE and loss analysis"></a>

[Missing-data scenario](public-projects/production-telemetry-lab/evidence/missing-1280.png) · [Mobile dashboard](public-projects/production-telemetry-lab/evidence/complete-390.png)

| Complete simulated shift | Observed result |
| --- | --- |
| Valid intervals | 30/30 |
| OEE | 68.0% |
| Good / total parts | 551 / 555 |
| Missing-interval scenario | KPI withheld |

[Run the lab](public-projects/production-telemetry-lab/README.md) · [Register map and metric definitions](public-projects/production-telemetry-lab/docs/design.md) · [Actual CI](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47346752520)

### [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub)

**Information systems · Python / Flask / SQLite**

A machine observation becomes an assigned incident, traceable review and a process-insights record. Explore access controls, duplicate prevention, version conflicts and a local recovery rehearsal.

<a href="https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/dashboard.jpg"><img src="public-projects/quality-operations-hub/evidence/dashboard.jpg" width="650" alt="Actual Quality Operations Hub dashboard in Chromium, using fictional records"></a>

[Source & quick start](https://github.com/mahdi-gholampour/Quality-Operations-Hub) · [Architecture](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/design.md) · [Process insights](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/process-insights.jpg) · [Verification](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/standalone-verification.json)

### [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab)

**Computer vision · NumPy / SciPy / Pillow**

A reproducible comparison of three classical anomaly-localization approaches on generated steel-like textures, with separate calibration, standard and stress experiments.

<a href="https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/v2-gallery.png"><img src="docs/evidence/reviewer-preview.png" width="650" alt="Actual synthetic execution: no anomaly, flagged surface anomaly, and acquisition failure"></a>

[Source & experiments](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) · [Results and failure analysis](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/README.md) · [Detector](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/steel_inspection/detector.py)

### [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics)

**Data processing · Python / JSON / CSV**

Traceable confidence and duplicate filtering, product counts and an inventory-review queue. In the fictional fixture, six detections become four retained observations and three products requiring review.

[Source & quick start](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) · [JSON result](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/examples/expected-report.json) · [Review CSV](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/examples/expected-review.csv)

**Connected example:** [Inspection-to-incident case study](docs/inspection-to-incident.md) · [Reproduce the full review](docs/reviewer-guide.md) · [Verification](docs/portfolio-verification.md)

[![Portfolio engineering quality](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/portfolio-quality.yml/badge.svg?branch=main)](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/workflows/portfolio-quality.yml)

The runnable labs are later portfolio development using generated or fictional inputs. The original academic and research projects are described separately; the labs do not establish factory deployment or prior industrial experience. [Evidence, contributions and access](portfolio/evidence-and-access.md).

## Technical focus

| Area | Methods and inspectable examples |
| --- | --- |
| Applied AI / computer vision | [YOLO research context](portfolio/smart-retail-inventory.md), [OpenCV / ViT](portfolio/facial-expression-recognition.md), [image evaluation](portfolio/tinplate-print-inspection.md) |
| Document intelligence / data | [PDF routing](portfolio/document-intelligence-rag.md), [text preprocessing and classification](portfolio/sentiment-analysis.md), [structured data contracts](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/docs/design.md) |
| Software & information systems | [Python, Flask, SQLite, SQL](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/design.md), [PHP/MySQL](portfolio/pharmacy-ecommerce.md), [async API integration](portfolio/persian-ai-translator.md) |
| Industrial data and telemetry | [Modbus/TCP read-only simulation, data quality, SQLite historian and shift KPIs](public-projects/production-telemetry-lab/docs/design.md) |
| Engineering practice | [Reproduction and integration](docs/portfolio-verification.md), [local service recovery](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/recovery-rehearsal.md) |

## Background

- **Education & research:** B.Sc. Computer Engineering, Shahrekord University; applied AI research and three terms as a teaching assistant.
- **Professional exposure:** workstation and user support at Bank Melli Iran; e-commerce operations at Plus Darou.
- **Focus:** early-career opportunities in industrial digital transformation, applied AI, and information systems.

## معرفی کوتاه

فارغ‌التحصیل مهندسی کامپیوتر دانشگاه شهرکردم. زمینه فعالیت‌ها و پژوهش‌هایم شامل بازرسی تصویری صنعتی، پردازش اسناد، هوش مصنوعی کاربردی و سیستم‌های اطلاعاتی است. به استفاده از فناوری برای بهبود فرایندهای عملیاتی و تصمیم‌گیری قابل پیگیری علاقه دارم.

[همه پروژه‌ها و نمونه‌کارها](portfolio/README.md) · [LinkedIn](https://www.linkedin.com/in/mohammad-mahdi-gholampour-89443242a/)
