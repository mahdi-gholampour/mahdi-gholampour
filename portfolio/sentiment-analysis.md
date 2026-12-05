# IMDb Sentiment Analysis

**Python · Selenium · TF-IDF · scikit-learn**

[← Portfolio overview](../README.md)

## Original work
Review collection with Selenium, text preprocessing and exploratory comparison of binary sentiment classifiers.

## Historical portfolio evaluation
The recorded AI-assisted refactor used normalized-text deduplication and training-only TF-IDF. The shared cleaned corpus contained 4,910 records, with 982 reserved for validation. A later evaluator revision groups feature-equivalent texts before the split; the archived corpus has not been rerun with that revised split. The numbers below remain historical.

## Recorded validation results (prior evaluator)
| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Majority | 81.06% | 44.77% |
| Linear SVM | 86.66% | 72.13% |

![Shared validation comparison](../assets/nlp-validation.svg)

Labels are derived from ratings; results describe one validation split, not an independent benchmark. The companion ensemble project uses the same corpus and evaluator. No original review texts are published.

## Interpreting the comparison
The majority baseline already labels 81.06% of validation rows correctly. Macro F1 gives the two labels equal weight when summarizing F1. Read both columns before interpreting the linear SVM result.

## Relevance
Data collection, cleaning, feature extraction and experimental evaluation. The [public source](https://github.com/mahdi-gholampour/IMDb-Sentiment-and-Ensemble-Source) includes historical collection and preparation scripts, the original modeling notebook and the maintained evaluator. Original reviews remain excluded.

[← Back to portfolio](../README.md)
