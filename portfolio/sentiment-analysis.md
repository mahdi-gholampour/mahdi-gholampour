# Web Data Collection & Sentiment Analysis

**Scope:** An experimental Python pipeline for collecting movie reviews, preparing text data and comparing sentiment classifiers.

## Engineering work
- Automated web data collection using Selenium.
- Cleaned and transformed review data into tabular datasets.
- Experimented with TF-IDF and count-based feature extraction.
- Compared classifiers including Naive Bayes, decision trees, logistic regression, MLP and SVM.

## Evaluation
The notebooks include classification and ROC-AUC evaluation. The experiments should be rerun using a leakage-safe preprocessing pipeline and class-aware metrics before reporting a definitive benchmark.

## Technology
Python · Selenium · Pandas · Scikit-learn · NLP

**Status:** Source archive reviewed for this portfolio summary. Public source release and reproducible evaluation are pending.

## Refactored validation

A new pipeline with train-only TF-IDF and normalized-text deduplication was evaluated on 4,910 recovered cleaned reviews. Linear SVM reached 86.66% validation accuracy and 72.13% macro-F1 on a 982-review holdout. This is a single-split validation, not an independent test result. Near-duplicate and movie-level leakage checks remain pending.
