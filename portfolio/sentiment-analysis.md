# IMDb Sentiment Analysis

**Python · Selenium · TF-IDF · scikit-learn**

[← Portfolio overview](../README.md)

## Original work
Review collection with Selenium, text preprocessing and exploratory comparison of binary sentiment classifiers.

## Portfolio edition
An AI-assisted evaluation refactor uses normalized-text deduplication and training-only TF-IDF. The shared cleaned corpus contains 4,910 records, with 982 reserved for validation.

## Recorded validation results
| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Majority | 81.06% | 44.77% |
| Linear SVM | 86.66% | 72.13% |

![Shared validation comparison](../assets/nlp-validation.svg)

Labels are derived from ratings; results describe one validation split, not an independent benchmark. The companion ensemble project uses the same corpus and evaluator. No original review texts are published.

## Interpreting the comparison
The majority baseline already labels 81.06% of validation rows correctly. Macro F1 gives the two labels equal weight when summarizing F1. Read both columns before interpreting the linear SVM result.

## Relevance
Data collection, cleaning, feature extraction and experimental evaluation. Source remains private.

[← Back to portfolio](../README.md)
