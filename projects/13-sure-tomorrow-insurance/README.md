# Sure Tomorrow: machine learning tasks for an insurance company

*kNN · Linear algebra · Data masking*

## Business question

The insurer Sure Tomorrow wants to evaluate four uses of machine learning: finding similar customers for marketing, predicting whether a customer will receive a benefit, predicting how many benefits, and protecting personal data without hurting the model.

## Data

`insurance_us.csv`: gender, age, salary, number of family members and insurance benefits received.

## Approach

1. Nearest-neighbor search with Euclidean and Manhattan distances, with and without feature scaling.
2. kNN classifier with k chosen by 5-fold cross-validation on the training set (scaler inside a pipeline), compared against random baselines and a one-line age rule.
3. Linear regression implemented from scratch with the normal equation and checked against scikit-learn.
4. Data obfuscation by multiplying the features by a random invertible matrix, with an analytical proof and a numerical check that predictions do not change.

## Results

- Scaling is essential for kNN: without it, similarity depends almost only on salary.
- kNN classifier: **test F1 = 0.955** (95% CI: 0.932 to 0.976) with scaled data and k = 1, against at most 0.58 unscaled and 0.20 for the best random baseline. Duplicated customers do not inflate the result.
- **A one-line rule, "age 42 or older", reaches F1 = 0.971.** Benefits depend almost entirely on age, so the simple, transparent rule should be the benchmark for any model.
- The from-scratch linear regression gets RMSE = 0.34 and R² = 0.43, identical with and without scaling, and matches scikit-learn.
- Obfuscation does not change the predictions: RMSE = 0.3436 with original and with masked data.

![kNN cross-validated F1 by number of neighbors, scaled vs. unscaled](images/knn_f1.png)

## Tools

pandas, NumPy, scikit-learn, seaborn

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
