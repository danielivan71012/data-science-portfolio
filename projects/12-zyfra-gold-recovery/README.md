# Zyfra: predicting gold recovery in an ore-processing plant

*Regression · Custom metric · Industrial data*

## Business question

Zyfra develops efficiency solutions for heavy industry. Build a prototype model that predicts the amount of gold recovered from gold ore, at the rougher stage and at the final stage, to help avoid unprofitable process parameters.

## Data

Hourly measurements from the flotation and purification process (`gold_recovery_train/test/full.csv`).

## Approach

1. Verified the recovery formula against the dataset (mean absolute error of 9.3e-15).
2. Excluded the 34 columns missing from the test set: they are measured after the process, so using them would leak information.
3. Analyzed how metal concentrations change across stages and compared the feed particle size in train and test.
4. Implemented the combined sMAPE metric (25% rougher, 75% final) and compared models, including LightGBM, with cross-validation on unshuffled, time-ordered blocks.
5. Checked that the improvement over the baseline is real with a day-block bootstrap, and measured permutation importance on the test set.

## Results

- Gold concentration rises from a median of 7.6% in the feed to 44.9% in the final concentrate.
- Best model in cross-validation: LightGBM with a combined sMAPE of **8.63%**, against 9.78% for a median baseline.
- On the test set: **8.80%** (rougher 7.56%, final 9.21%), against 9.44% for the baseline.
- The improvement is small but real: 0.64 points, with a day-block bootstrap 95% CI of 0.27 to 1.04. The parameters available before the process explain only part of the recovery; next steps are features that summarize the previous hours.

![Metal concentration by stage](images/metal_concentration.png)

![Predicted and actual recovery](images/predicted_vs_actual.png)

## Tools

pandas, NumPy, scikit-learn, LightGBM, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
