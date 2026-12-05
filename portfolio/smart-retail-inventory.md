# Smart Retail Inventory Intelligence

**YOLOv8 · Python · COCO/YOLO data preparation**

[← Portfolio overview](../README.md)

## Problem
Convert visual product observations into structured counts and inventory-review information.

## Original work
The undergraduate notebook selected 5,000 training and 1,000 validation images from a dataset with 200 product classes, prepared YOLO annotations and explored a detector baseline, product counts and category-based recommendations.

## Portfolio edition
A separate, AI-assisted deterministic analytics module consumes prepared detection records, filters confidence and overlapping boxes, aggregates counts and produces reference-inventory review states. Fifteen offline tests passed in the historical private-module review; that count is distinct from the separate public extension below.

## Example: fictional observations
![Synthetic retail analytics output](../assets/retail-sample.svg)

The illustration summarizes an older fictional private-module fixture, not the current public extension. The current public extension uses six supplied detections, four retained and three products requiring review. It is not a real shelf scan. The historical detector was exploratory; the module tests do not establish detector accuracy or physical stock accuracy.

## Public runnable extension

[Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics) provides a separately engineered, AI-assisted implementation of detection-record validation, traceable filtering and reference inventory review. It includes a reproducible synthetic fixture, JSON and CSV reports, and 29 tests verified on Python 3.11 and 3.12 in [independent GitHub Actions](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/actions/runs/47337634131). No private detector, original data or model assets are distributed.

## Relevance
Data preparation and business-rule integration for retail process improvement. The [public research source](https://github.com/mahdi-gholampour/Retail-Observation-Analytics/tree/main/research/smart-retail) includes the original project’s standalone processing and inventory-review code and the independent notebook cells. The integrated detector, original report, dataset and model weights remain private or external.

[← Back to portfolio](../README.md)
