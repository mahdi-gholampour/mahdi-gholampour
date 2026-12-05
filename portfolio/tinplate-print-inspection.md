# Tinplate Print Quality Inspection

**Research-stage reference comparison · Color science · Controlled evaluation**

[Portfolio](README.md) · [Evidence policy](evidence-and-access.md) · [Run the public source](https://github.com/mahdi-gholampour/Tinplate-Print-Inspection-Offline)

## 1. Engineering problem

Comparing a printed metal surface with reference artwork requires distinguishing local color deviations and scratches from image-acquisition effects. A useful inspection workflow needs repeatable color measurements and spatial evidence, not just a visual pass/fail impression.

## 2. Approach and design decisions

The Phase 1 research prototype studies paired-image auditing, CIELAB conversion, CIEDE2000 color differences and controlled ground-truth masks. Reference comparison is interpretable, but alignment and acquisition conditions are critical.

| Decision area | Why it matters |
|---|---|
| Paired reference and target | Establish correspondence before comparing color |
| Pixel-level difference | Localize deviations instead of using a single whole-image score |
| Ground-truth masks | Quantify localization on controlled examples |
| Nuisance controls | Separate print changes from illumination and alignment |

## 3. Evidence boundary

![Actual generated target, ground truth and predicted masks](evidence/tinplate-synthetic.png)

The public edition pins its Python 3.12 dependencies and checks every non-timing field against the archive. All three tests passed at `b70ffb4`, and all 12 rows reproduced. Floating dependencies had changed three rows in an earlier run. The algorithm and archived results were preserved. Examples from the synthetic experiments:

| Input condition | Result |
| --- | --- |
| Ink spot and scratch | IoU 1.0000 for each |
| Translation only | 11.9093% pixel false positives before known-shift correction, 0% after |
| Illumination change only | 72.6794% pixel false positives |

The known shift is supplied by the generator. Real print artwork or images are outside this evidence.

## 4. Industrial relevance and qualification

A practical system would require calibrated image capture, independent registration, rights-cleared reference/print pairs, held-out artwork or batches, and threshold selection based on representative defect and nuisance conditions. Evaluate false alarms and repeatability as well as localization. No real-line color tolerance or production acceptance is established by the synthetic results.

## 5. Provenance and access

The public edition of Tinplate includes the original paired-image auditing and color-difference implementation, synthetic inputs, masks, and reproducible metrics. Factory inputs and artwork are excluded. The [steel inspection lab](../public-projects/steel-surface-inspection-lab/README.md) remains a separate surface-inspection demonstration.

[Public release](https://github.com/mahdi-gholampour/Tinplate-Print-Inspection-Offline) · [Validation and limitations](https://github.com/mahdi-gholampour/Tinplate-Print-Inspection-Offline/blob/main/docs/validation.md) · [GitHub Actions](https://github.com/mahdi-gholampour/Tinplate-Print-Inspection-Offline/actions/runs/47506027707)
