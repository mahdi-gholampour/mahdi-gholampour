# Text Classification & Ensemble Learning

**Scope:** Experimental comparison and optimization of text classification models.

## Engineering work
- Explored TF-IDF and count-based text representations.
- Compared XGBoost, LightGBM, logistic regression and other classifiers.
- Implemented stacking experiments and explored combined feature representations.
- Used Optuna for hyperparameter optimization.

## Evaluation considerations
The stored experiments are exploratory. Class imbalance, preprocessing leakage and the feature-combination workflow need further validation. No headline accuracy figure is presented as an independently verified result.

## Technology
Python · Scikit-learn · Optuna · XGBoost · LightGBM

**Status:** Notebook archive reviewed; reproducibility and public source release pending.

## Refactored validation

A new stacking experiment on the recovered sentiment dataset achieved 87.07% accuracy and 75.74% macro-F1 on 982 validation reviews. The refactor uses five-fold stacking with individual TF-IDF pipelines. This is not a reproduction of the original LightGBM/Optuna experiments. No independent test benchmark is claimed.
