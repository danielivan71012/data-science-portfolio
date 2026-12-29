# Megaline: recommending a mobile plan from customer behavior

*Classification · Model selection*

## Business question

Many Megaline subscribers still use legacy plans. Build a model that recommends one of the newer plans, Smart or Ultra, from a customer's monthly behavior, with an accuracy of at least 0.75.

## Data

`users_behavior.csv`: monthly calls, minutes, messages and data traffic per customer, and the plan they use.

## Approach

1. 60/20/20 split into train, validation and test.
2. Tuned a decision tree and a random forest on the validation set and compared them with logistic regression (scaled inside a pipeline), confirming the choice with stratified 5-fold cross-validation.
3. Evaluated the selected model once on the test set, with a bootstrap confidence interval, a most-frequent-class baseline, permutation importance and an error profile.

## Results

- Cross-validated accuracy: random forest 0.809, decision tree 0.793, logistic regression 0.747.
- **Test accuracy: 0.799** (95% CI: 0.770 to 0.830; target: 0.75), 11.5 percentage points above the baseline (0.684). Data usage is the most important feature.
- Weak point: the model identifies only 52% of Ultra customers. But the Ultra customers it misses use a median of 17 GB per month, like a typical Smart customer: many are probably paying for a plan they do not need.

![Confusion matrix on the test set](images/confusion_matrix.png)

## Tools

pandas, scikit-learn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
