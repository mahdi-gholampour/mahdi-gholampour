# Tinplate Print Quality Inspection

**Research prototype · Computer vision · Industrial quality inspection**

## Engineering problem
Compare a printed surface with a digital reference, detect localized deviations and evaluate color consistency without mistaking acquisition variation for a print defect.

## Implemented Phase 1
The original Python prototype includes paired-image dataset auditing, CIELAB conversion, CIEDE2000 difference maps and quantitative evaluation of six synthetic scenarios.

## Reproduced evidence
All 12 experimental rows were reproduced with identical non-timing metrics. Synthetic ink-spot and scratch cases achieved IoU 1.0000; local color change achieved 0.9949. Illumination changes produced a high false-positive rate, demonstrating a known limitation.

These are controlled synthetic results, not a production-line benchmark. Real imaging, automatic registration, calibration and representative industrial validation remain pending.

Source and visual outputs are maintained in a private project repository.
