# Steel Surface Defect Detection

**Research-stage industrial inspection · Computer vision · Evaluation**

[Portfolio](README.md) · [Public inspection lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) · [Connected information system](https://github.com/mahdi-gholampour/Quality-Operations-Hub)

## 1. Engineering problem

Surface-inspection workflows must balance anomaly localization, input quality, repeatable evaluation and traceability. A detector alone does not establish whether an industrial product should be accepted or rejected.

## 2. Research focus and design intent

The restricted research prototype explores image data quality, annotation review, detector evaluation and operator-oriented local inspection records. The conceptual workflow separates authorized acquisition, visual evidence, inspection results and review. Details of the original implementation, factory data, unpublished measurements and weights remain restricted.

| Decision area | Engineering reason |
|---|---|
| Data and annotation review | Establish what the detector is expected to localize |
| Repeatable evaluation | Separate tested software behavior from detector performance |
| Structured results | Preserve spatial evidence and make a review workflow possible |
| Operator review | Avoid treating model output as automatic product disposition |

## 3. Inspectable public evidence

The [independent Steel Surface Inspection Lab](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) implements a separate classical-vision baseline on procedural textures. Its two protocols compare global, local and detrended residual scoring, including weak contrast, blur and directional texture. The [actual generated gallery](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/608b7af196db3d2869bd2918a5fe3394134e3659/evidence/v2-gallery.png) and [full metrics and failure analysis](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab/blob/608b7af196db3d2869bd2918a5fe3394134e3659/evidence/README.md) are public. These are **not** original detector results or production photographs.

The [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) consumes the public inspection record through a validated import boundary, preserves evidence and records a human-owned incident lifecycle. See its [actual application evidence](https://github.com/mahdi-gholampour/Quality-Operations-Hub/blob/aedd6b06ce071bdccefef208c99005636417b9fd/evidence/README.md).

## 4. Evaluation and next acceptance gate

The original restricted workspace documents local model execution and software verification. Real industrial acceptance still requires permission-cleared representative steel images, independent ground truth, defect-specific recall and false-alarm criteria, camera/lighting qualification and repeated end-to-end timing. The public lab cannot establish those requirements.

## 5. Provenance and access

The original research and the separate AI-assisted public laboratory are distinct. No private code, images, unpublished results, checkpoint or customer identity is published on this page. [Evidence policy](evidence-and-access.md).
