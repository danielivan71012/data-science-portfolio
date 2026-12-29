# Beta Bank: predicting customer churn with imbalanced classes

*Classification · Class imbalance*

## Business question

Beta Bank is losing customers every month, and keeping an existing customer is cheaper than acquiring a new one. Predict whether a customer will leave soon, with an F1 score of at least 0.59 on the test set.

## Data

`Churn.csv`: demographics, account balance, products and activity of the bank's customers, and whether they left.

## Approach

1. Stratified 60/20/20 split into train, validation and test; preprocessing fitted on the training set only.
2. Trained baseline models without correcting the imbalance to measure its effect.
3. Compared four ways of handling imbalance: class weights, upsampling, downsampling and decision-threshold tuning.
4. Tuned the random forest and evaluated the final model once on the test set, with stratified bootstrap confidence intervals for F1 and ROC AUC.
5. Translated the model into a business tool with a cumulative gains curve, measured permutation importance on the test set and compared recall by country and gender.

## Results

- 20.4% of customers churn, so accuracy is not a useful metric.
- Without correction, the random forest reaches F1 = 0.593 on validation; with class weights it reaches 0.654.
- Final model (random forest, balanced class weights, 100 trees, depth 10): **F1 = 0.607** (95% CI: 0.571 to 0.645) and **ROC AUC = 0.858** (0.837 to 0.877) on the test set. The point estimate meets the 0.59 target, but the lower bound does not, so the margin is narrow.
- **Contacting the 20% of customers with the highest predicted risk reaches 60% of the churners**, three times more than calling at random.
- On unseen data, the most important features are number of products, age and balance.
- Recall is 0.78 in Germany but only 0.50 in Spain: the model should be reviewed before it is used there.

![Cumulative gains: share of churners reached by share of customers contacted](images/cumulative_gains.png)

![Final evaluation on the test set](images/final_evaluation.png)

## Tools

pandas, scikit-learn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
