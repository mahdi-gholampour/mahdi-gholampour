# Text Classification & Ensemble Learning

**TF-IDF · scikit-learn · Ensemble learning**

[← Portfolio overview](../README.md)

## Original work
Exploration of text feature representations, classifiers and stacking experiments.

## Portfolio edition
An AI-assisted maintained evaluator compares single classifiers and five-fold stacking on the training partition of the same review corpus as the IMDb project.

## Recorded validation results
| Model | Accuracy | Balanced accuracy | Macro F1 |
|---|---:|---:|---:|
| Linear SVM | 86.66% | 68.08% | 72.13% |
| Stacking | 87.07% | 72.66% | 75.74% |

![Shared validation comparison](../assets/nlp-validation.svg)

The two NLP repositories share their dataset and maintained evaluator; these are distinct experimental objectives, not two independent evaluations. The refactor does not reproduce the original LightGBM-based experiments. Results are single-split validation, not an independent test.

## Relevance
Model comparison, class imbalance awareness and reproducible evaluation. Source and original data remain private.

[← Back to portfolio](../README.md)
