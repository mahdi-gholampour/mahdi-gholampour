# Projects & research portfolio

[Profile](../README.md) · [Engineering reviewer guide](../docs/reviewer-guide.md) · [Evidence & access](evidence-and-access.md)

Explore the public portfolio applications, research case studies and separate source releases. The entries distinguish synthetic demonstrations, historical results and the public subset of the original research.

## Industrial decision support

- [Production Order Reconciliation](https://github.com/mahdi-gholampour/Production-Order-Reconciliation) · ERP–MES variance review and a versioned settlement export.
- [Steel FP&A Workbench](https://github.com/mahdi-gholampour/Steel-FPA-Workbench) · Profit reconciliation and sales-policy decisions against a cash floor.
- [Enterprise Document Review](https://github.com/mahdi-gholampour/Enterprise-Document-Review) · Page evidence, human approval and a JSON handoff.

These three AI-assisted applications use synthetic records and have independent fixtures and verification paths.

## Industrial research and document intelligence

| Project | Problem / focus | Public review |
| --- | --- | --- |
| [Steel Surface Defect Detection](steel-surface-defect-detection.md) | Localized inspection evidence, repeatable evaluation, human review | Case study · [separate steel lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) |
| [Tinplate Print Quality Inspection](tinplate-print-inspection.md) | Printed-metal reference comparison, color difference, acquisition effects | Case study · [public offline inspection](https://github.com/mahdi-gholampour/Tinplate-Print-Inspection-Offline) |
| [Intelligent Document Processing & RAG](document-intelligence-rag.md) | Heterogeneous PDFs, OCR preparation, region routing and provenance | Case study · [structural source release](https://github.com/mahdi-gholampour/Enterprise-Document-Review/releases/tag/router-structural-v7.4.0) |

## Applied AI, information systems and software

| Project | Original scope | Recorded public evidence |
| --- | --- | --- |
| [Real-Time Facial Expression Recognition](facial-expression-recognition.md) | Undergraduate capstone; face detection, ViT inference, temporal stabilization | Local single-video temporal validation · [public source](https://github.com/mahdi-gholampour/Facial-Expression-Recognition-Source) |
| [Smart Retail Inventory Intelligence](smart-retail-inventory.md) | Data preparation and YOLOv8 baseline; product observations | 6,000 selected images, exploratory training; [separate public analytics sample](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) |
| [Persian AI Translator Bot](persian-ai-translator.md) | Telegram translation and audio transcription | Documented offline software verification · [public source](https://github.com/mahdi-gholampour/Persian-AI-Translator-Bot-Source) |
| [Pharmacy E-Commerce System](pharmacy-ecommerce.md) | PHP/MySQL catalog, order and administrative workflows | Original relational design context; [local order-desk demo](https://github.com/mahdi-gholampour/Pharmacy-Order-Desk-Demo). The original storefront remains restricted. |
| [IMDb Sentiment Analysis](sentiment-analysis.md) | Selenium collection, cleaning and binary classification | Historical validation on 4,910 cleaned reviews · [public source](https://github.com/mahdi-gholampour/IMDb-Sentiment-and-Ensemble-Source) |
| [Text Classification & Ensemble Learning](text-classification.md) | Class-aware evaluation, stacking | Shared corpus and evaluator with IMDb; not a second independent dataset |
| [Flower Detection & Counting](flower-detection-counting.md) | Streamlit, hosted YOLOv8, image annotation | Actual offline overlay on synthetic predictions · [public source](https://github.com/mahdi-gholampour/Flower-Detection-and-Counting-Source) |

[![Recorded offline flower annotation output](../assets/flower-demo.png)](flower-detection-counting.md)

*Actual generated fixture output, not model inference on a real photograph.*

[![Historical shared NLP validation comparison](../assets/nlp-validation.svg)](sentiment-analysis.md)

*Recorded results from the earlier evaluator on a rating-derived validation split; not current-model or independent-test accuracy.*

## Runnable engineering examples

| Repository / lab | What you can inspect |
| --- | --- |
| [Production Telemetry Lab](../public-projects/production-telemetry-lab/README.md) | [Read-only protocol, historian and shift metrics](../public-projects/production-telemetry-lab/docs/design.md) · [Actual complete and incomplete shift verification](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47346752520) |
| [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) | [Actual application output](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/evidence/README.md), [design](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/docs/design.md), [service](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/8d9bfb7f7c23987f38c126962c3af861c8041c31/quality_hub/service.py) |
| [Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) | [Detector](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/steel_inspection/detector.py), [benchmark evidence](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/evidence/README.md), [case study](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/e38a24bf3011bbba0f1b4d5fbdef515230daf5f2/docs/case-study.md) |
| [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) | [Validation and analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/inventory_analytics/core.py), [design](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/docs/design.md), [actual review CSV](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/blob/0c30704c97a9beee235e1627fd932907a9c6efde/examples/expected-review.csv) |

These are separate AI-assisted public extensions of selected engineering concepts, with synthetic inputs. They are not additional original industrial deployments or a substitute for the private projects. [Run and review the connected portfolio](../docs/reviewer-guide.md) · [Verification and snapshot scope](../docs/portfolio-verification.md).

## Evidence and limits

Read each case study for the original work, subsequent portfolio-stage changes and limitations. The historical NLP experiments share one dataset; automated software checks and synthetic examples are not model-accuracy results. The industrial research case studies omit unpublished results and original assets. [Evidence policy](evidence-and-access.md).
