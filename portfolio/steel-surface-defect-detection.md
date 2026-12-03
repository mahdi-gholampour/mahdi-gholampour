# Steel Surface Defect Detection

**Computer vision · Object detection · Evaluation**

[← Portfolio overview](../README.md)

## Problem
Visual inspection of steel surfaces must balance defect localization, traceability and repeatable evaluation.

## Engineering focus
Research on image data quality, annotation review, detector evaluation and local visual inspection workflows. A private prototype connects inspection outputs with an operator-oriented dashboard and structured records.

## What the work demonstrates
- Awareness of dataset quality and the distinction between detector accuracy and software behavior.
- Design of an inspection workflow with reviewable image-level evidence.
- Local model execution and software verification are documented in the restricted project workspace.

## Industrial relevance
A potential foundation for quality review and process analytics; line integration and production acceptance require separate qualification.

## Public runnable engineering lab

[Steel Surface Inspection Lab](../public-projects/steel-surface-inspection-lab/README.md) is a separately authored, AI-assisted classical vision sample using procedural steel-like textures, generated masks and an independent evaluation protocol. It demonstrates anomaly localization, quality-screen abstention, evaluation, and traceable inspection outputs, with [36 passing tests on Python 3.12 and 3.13](https://github.com/mahdi-gholampour/mahdi-gholampour/actions/runs/47209127683). [Actual generated results and failure analysis](../public-projects/steel-surface-inspection-lab/evidence/README.md) are public. No original research source, factory data, unpublished research measurements or model assets were copied into the lab.

The companion [Quality Operations Hub](../public-projects/quality-operations-hub/README.md) imports the public lab's generated inspection JSON unchanged, validates its geometry and records an advisory quality incident with human responsibility, lifecycle and audit history. This is a separate synthetic local integration; it is not an interface to the original restricted detector or a real factory control system.

## Access
Research source, images, model weights, internal results and implementation details remain restricted. This page provides a high-level research overview only.

[← Back to portfolio](../README.md)
