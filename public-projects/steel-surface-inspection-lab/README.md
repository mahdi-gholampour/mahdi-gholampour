# Steel Surface Inspection Lab

**Public engineering sample · Industrial computer vision · Quality information systems**

A self-contained laboratory for steel-like surface anomaly localization, calibration-separated evaluation and advisory quality records. It implements the full image-to-report workflow, without distributing the original restricted industrial research source, real factory images or model weights.

[Protocol and design decisions](docs/protocol.md) · [Detector](steel_inspection/detector.py) · [Tests](tests) · [Public project index](../README.md)

## Engineering approach

- Reproducible, steel-like synthetic textures with generated defect masks.
- Global intensity-residual and two-scale local contrast baselines; a third robust row/column detrending method in the second protocol.
- Quality-screen abstention, deterministic connected components, mask localization and exclusive-coordinate boxes.
- Calibration-only parameter selection, independent simulator seeds for test, and separate stress scenarios.
- Pixel IoU, precision/recall/F1, frame confusion, abstention and scenario-level reporting.
- Traceable inspection JSON with image SHA-256, residual/mask PNGs and annotation overlay; HTML, JSON and CSV benchmark outputs.

```mermaid
flowchart LR
    A[Authorized PNG or generated frame] --> B[Input and quality screen]
    B -->|Inspectable| C[Global or local residual]
    C --> D[Threshold and components]
    D --> E[Advisory inspection record]
    B -->|Uninspectable| E
    E --> F[Operator review]
    G[Generated ground truth] --> H[Benchmark metrics]
    D --> H
    H --> I[HTML, JSON, CSV and gallery]
```

The operator review is represented by an advisory record, not an implemented factory control system.

## Quick start

From this directory, with Python 3.12 or 3.13:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m steel_inspection benchmark --protocol v2 --output outputs/benchmark
python -m steel_inspection inspect outputs/benchmark/example-input.png --config outputs/benchmark/selected-detrended.json --output outputs/single
```

Use new output directories for each run. After installation, runtime is local; no API keys, model downloads, GPU, external services or original data are required. On Windows activate the environment using its Scripts directory.

Open `outputs/benchmark/report.html` in a browser. The generated benchmark includes:

| Output | Purpose |
|---|---|
| report.json | Fixed protocol, selected settings, candidate scores, aggregate and scenario metrics |
| frames.csv | Per-frame method, scenario, advisory status and pixel confusion |
| gallery.png | Actual generated inputs, masks, predicted overlays and pixel-error views |
| selected-*.json | Settings selected exclusively on calibration |
| timing.json | Environment-specific in-memory inspection timing |
| example-input.png / example-truth.png | Reproducible generated example and mask |

The single-image command creates `inspection.json`, `mask.png`, `residual.png` and `overlay.png`. Quality-screen failures are explicitly marked uninspectable. A frame without a flag is not certified defect-free.

## Evaluation design

Two versioned experiments are retained. The initial V1 benchmark used 48 calibration, 72 test and 32 stress frames; two methods searched a ten-configuration grid. Its stress results motivated V2: 80 fresh calibration frames, 72 fresh standard test frames and 32 fresh stress frames, three methods and a 24-configuration grid per method. Calibration V2 includes challenging scenarios while held-out V2 instances use separate seeds. The simulator family is shared; neither experiment is a real-world benchmark. Run `--protocol v1` to reproduce the original experiment. See [V1 protocol](docs/protocol.md) and [V2 protocol](docs/protocol-v2.md).

## Structure

```text
steel_inspection/   Simulator, detector, metrics, reporting and CLI
tests/              Domain, protocol and subprocess checks
tools/              Full benchmark contract validation
docs/               Protocol, provenance and qualification boundaries
```

## Provenance and intended use

This is a new AI-assisted public engineering extension inspired by the industrial inspection problem, written independently from the restricted steel and print-quality research. It uses classical image processing, not a trained deep-learning model. All examples are procedural, and the simulator is not representative evidence of real hot-rolled steel production. The sample demonstrates traceable inspection and evaluation design; it does not claim production accuracy, camera/PLC integration, manufacturing deployment or industrial certification.

[Original research overview](../../portfolio/steel-surface-defect-detection.md) (restricted source remains private).
