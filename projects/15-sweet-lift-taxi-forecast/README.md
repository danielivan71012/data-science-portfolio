# Sweet Lift Taxi: forecasting next-hour airport demand

*Time series · Feature engineering · Forecasting*

## Business question

Sweet Lift Taxi wants to attract more drivers during peak hours at airports. The goal is to predict the number of taxi orders for the next hour with an RMSE of 48 or less on the test set.

## Data

Timestamps of taxi orders at airports (`taxi.csv`), resampled to one-hour intervals.

## Approach

1. Analyzed trend and seasonality (daily and weekly patterns).
2. Built calendar features, lag features (including 24, 48 and 168 hours) and rolling statistics, using only past values.
3. Kept the last 10% of the series as the test set, with no shuffling.
4. Selected the model with time-ordered cross-validation (`TimeSeriesSplit`), so every validation fold comes after its training data.
5. Compared it against three naive forecasts, including the seasonal naive "same hour last week".
6. Estimated a day-block bootstrap confidence interval for the test RMSE, ran a rolling-origin evaluation (retraining every day) and built 90% prediction intervals from out-of-sample errors (a conformal approach).

## Results

- The model chosen by cross-validation is a **linear regression** on the engineered features (cross-validation RMSE 22.67).
- **Test RMSE: 34.92** orders per hour (95% CI: 31.0 to 38.0; target: 48 or less). Mean absolute error: 25.7.
- The hardest baseline to beat is the seasonal naive "same hour last week" (RMSE 39.33). The model beats it by 11%; the random forest does not beat it at all. Much of the signal is the weekly pattern.
- Retraining every day barely changes the error (34.69 vs. 34.92), so periodic retraining is enough.
- A 90% prediction interval built from historical errors covers only 73% of the test hours (80% with the most recent errors): demand grew and became more volatile, so intervals need regular recalibration.

![Predicted and actual orders on the test set](images/predictions_vs_actual.png)

![Daily and weekly seasonality](images/seasonality.png)

## Tools

pandas, statsmodels, scikit-learn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
