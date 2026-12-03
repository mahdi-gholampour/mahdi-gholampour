# Smart Retail Inventory Intelligence

**YOLOv8 · Python · COCO/YOLO data preparation**

[← Portfolio overview](../README.md)

## Problem
Convert visual product observations into structured counts and inventory-review information.

## Original work
The undergraduate notebook selected 5,000 training and 1,000 validation images from a dataset with 200 product classes, prepared YOLO annotations and explored a detector baseline, product counts and category-based recommendations.

## Portfolio edition
A separate, AI-assisted deterministic analytics module consumes prepared detection records, filters confidence and overlapping boxes, aggregates counts and produces reference-inventory review states. Fifteen offline tests passed in the documented review.

## Example: fictional observations
![Synthetic retail analytics output](../assets/retail-sample.svg)

The illustration summarizes the maintained synthetic input and output: five supplied detections, three retained, with a product not observed flagged for review. It is not a real shelf scan. The historical detector was exploratory; the module tests do not establish detector accuracy or physical stock accuracy.

## Public runnable extension

[Retail Observation Analytics](../public-projects/retail-observation-analytics/README.md) provides a separately engineered, AI-assisted implementation of detection-record validation, traceable filtering and reference inventory review. It includes a reproducible synthetic fixture, JSON and CSV reports, and 29 tests verified on Python 3.11 and 3.12 in [GitHub Actions](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47206528360). No private detector, original data or model assets are distributed.

## Relevance
Data preparation and business-rule integration for retail process improvement. Original research source and training assets remain private.

[← Back to portfolio](../README.md)
