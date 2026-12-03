# Tinplate Print Quality Inspection

**Research-stage reference comparison · Color science · Controlled evaluation**

[Portfolio](README.md) · [Evidence policy](evidence-and-access.md)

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

## 3. Previously documented synthetic results

| Condition | Raw IoU |
|---|---:|
| Ink spot | 1.0000 |
| Scratch | 1.0000 |
| Local color change | 0.9949 |

All 12 experimental rows were reproduced with identical non-timing metrics. These previously documented values are from controlled synthetic cases, not measurements on a production line. Illumination variation showed that acquisition calibration is necessary; translation correction in a controlled example should not be confused with validated automatic registration.

## 4. Industrial relevance and qualification

A practical system would require calibrated image capture, independent registration, rights-cleared reference/print pairs, held-out artwork or batches, and threshold selection based on representative defect and nuisance conditions. Evaluate false alarms and repeatability as well as localization. No real-line color tolerance or production acceptance is established by the synthetic results.

## 5. Provenance and access

Original source, detailed visual outputs, research data and unpublished results remain restricted. The public [steel inspection lab](../public-projects/steel-surface-inspection-lab/README.md) is a separate engineering demonstration of general surface-inspection and evaluation principles, not a public version of this print-inspection prototype.
