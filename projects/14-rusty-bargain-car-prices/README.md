# Rusty Bargain: used-car price prediction

*Regression · Gradient boosting · Speed vs. quality*

## Business question

Rusty Bargain is building an app that tells users the market value of their car. The company cares about three things: prediction quality, prediction speed and training time.

## Data

About 354,000 used-car listings (`car_data.csv`) with technical specifications, mileage, registration date and price in euros.

## Approach

1. Cleaned impossible values (registration years, power, prices) and handled missing categories explicitly.
2. Split the data into train / validation / test (60/20/20).
3. Compared a mean-price baseline, linear regression (sanity check), random forest, LightGBM and CatBoost on validation RMSE, training time and prediction time.
4. Evaluated the selected model once on the untouched test set, with a bootstrap 95% confidence interval for the RMSE.
5. Analyzed where the model fails (error by price band) and measured permutation importance on the test set.

## Results

| Model | Validation RMSE (EUR) | Training (s) | Prediction (s) |
|---|---|---|---|
| **LightGBM** | **1,485** | 8.2 | 2.20 |
| CatBoost | 1,549 | 67.4 | 0.16 |
| Random forest | 1,610 | 6.9 | 0.19 |
| Linear regression | 2,570 | 1.9 | 0.07 |
| Mean-price baseline | 4,590 | 0.0 | 0.00 |

- **LightGBM** is the best model: RMSE of **1,480 EUR on the test set** (95% CI: 1,458 to 1,504), against 4,622 EUR for always predicting the mean price and 2,570 EUR for linear regression.
- Mean absolute error is 930 EUR and the median percentage error is 18.6%. The error is uneven: 49% for the cheapest fifth of cars and 10% for the most expensive fifth, so the app should show a **price range**, not a single number.
- Prediction takes microseconds per car, more than enough for an app that prices one car at a time.
- On unseen data, the most important features are registration year, engine power and mileage.
- Timings depend on the machine; what matters is the relative comparison.

![Model comparison: RMSE, training time and prediction time](images/model_comparison.png)

## Tools

pandas, scikit-learn, LightGBM, CatBoost, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
