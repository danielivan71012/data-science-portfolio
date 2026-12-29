# Interconnect: predicting telecom customer churn (and fixing a data leak)

*Classification · Data leakage · Point-in-time features · Capstone project*

## Business question

Interconnect, a telecom operator, wants to identify customers who are about to cancel so it can offer them retention promotions. This was the capstone project of the TripleTen Data Science bootcamp.

## Data

Four tables keyed by `customerID` (contract, personal, internet and phone services) for 7,043 customers, extracted on 1 February 2020. All cancellations happened between October 2019 and January 2020.

## Approach

1. Audited my original submission, which reported AUC-ROC = 0.92 and F1 = 0.76, and found a **data leak**: tenure was counted up to February 2020 for every customer, but churned customers stopped paying when they left, so comparing `TotalCharges` with tenure reveals who had already gone.
2. Proved the leak three ways: the original model reproduced (AUC 0.934), a single ratio with no model at all (AUC 0.942) and the same model without `TotalCharges` (AUC 0.843).
3. Rebuilt the problem with point-in-time features: a snapshot of the customers active on 1 October 2019 (before the first cancellation), predicting who cancels in the next four months, with tenure measured at the cut-off and `TotalCharges` dropped.
4. Compared a majority-class baseline, logistic regression, random forest and CatBoost with 5-fold cross-validation inside pipelines; chose the decision threshold on out-of-fold predictions and used the test set once.
5. Reported bootstrap confidence intervals, a cumulative gains curve, permutation importance and recall by segment.

## Results

| Version | Test AUC-ROC | Test F1 |
|---|---|---|
| Original submission (with leak) | 0.92 | 0.76 |
| **Point-in-time model, no leak (random forest)** | **0.858** (95% CI: 0.839 to 0.878) | **0.619** (0.586 to 0.653) |
| One-line rule: month-to-month contract | - | 0.576 |

- Without the leak the original targets (AUC 0.88, F1 0.75) are not met, and the notebook says so. The honest model still beats the simple rule and is useful for prioritizing: **calling the 20% of customers with the highest risk reaches 54% of the churners** (69% with 30%).
- Logistic regression, random forest and CatBoost are within 0.004 AUC in cross-validation, so the simpler model would be an equally valid choice.
- Churn drivers: month-to-month contracts (43% churn vs. 3% on two-year contracts), fiber-optic internet (39% vs. 16% on DSL), electronic-check payment and short tenure.
- 41% of the customers who signed up after the cut-off had already left within a few months: onboarding is the most fragile stage and needs its own program.

![The leak: amount paid vs. amount expected from tenure counted to February 2020](images/leakage_diagnosis.png)

![Churn rate by contract, internet service, payment method and tenure](images/churn_drivers.png)

![Cumulative gains on the test set](images/cumulative_gains.png)

## Tools

pandas, NumPy, scikit-learn, CatBoost, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
