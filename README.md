# Data Science & Data Analysis Portfolio

**Daniel De Jesus** · Software Engineer · Tijuana, B.C. / San Diego, CA · [LinkedIn](https://www.linkedin.com/in/daniel-de-jesus-92a249454)

I am a software engineer who works with data: at my current job I build internal software and analyze sales and
financial data in SQL and Python. I trained in data science through the TripleTen Data Science bootcamp (2025–2026)
and I am finishing a degree in Software Engineering at CESUN University.

This repository contains 15 projects from that bootcamp, including the capstone, reworked for publication. Each notebook opens with an
executive summary, validates its data automatically, reports uncertainty (confidence intervals, not just point
estimates), compares every model against a simple baseline, and closes with limitations and next steps. Every notebook
was re-run from top to bottom before publishing, so the saved outputs are the real results of the code you see.

**Quick start for reviewers:** read [Interconnect](projects/17-interconnect-churn-prediction) (capstone: finding and fixing a data leak),
[OilyGiant](projects/11-oilygiant-well-selection) (ML + risk analysis),
[Megaline revenue](projects/05-megaline-plan-revenue-analysis) (business analysis + statistics) and
[Sweet Lift Taxi](projects/15-sweet-lift-taxi-forecast) (time series). Each README takes about two minutes.

## Featured projects

### Machine learning

| Project | Business question | Result |
|---|---|---|
| [Interconnect: telecom churn (capstone)](projects/17-interconnect-churn-prediction) | Which customers will cancel in the next four months? | Found a leak behind the original AUC of 0.92; honest point-in-time model: AUC 0.858, top 20% riskiest customers capture 54% of churners |
| [OilyGiant: where to drill 200 oil wells](projects/11-oilygiant-well-selection) | Which of three regions maximizes profit with less than 2.5% risk of loss? | Region 1: 4.56 M USD expected profit, 1.5% risk (bootstrap); the decision only holds within a 0.3% price margin |
| [Rusty Bargain: used-car price prediction](projects/14-rusty-bargain-car-prices) | Which model gives the best trade-off between accuracy and speed for a pricing app? | LightGBM, test RMSE 1,480 EUR (95% CI: 1,458 to 1,504), 68% below a mean-price baseline |
| [Sweet Lift Taxi: next-hour demand forecast](projects/15-sweet-lift-taxi-forecast) | How many taxis will be ordered at the airport in the next hour? | Test RMSE 34.9 (target 48), 11% better than the seasonal naive "same hour last week" |

### Data analysis

| Project | Business question | Result |
|---|---|---|
| [Megaline: which prepaid plan brings in more revenue?](projects/05-megaline-plan-revenue-analysis) | Which plan should advertising favor? | Ultimate: +11.61 USD per customer-month (95% CI: 5.97 to 17.10), about 139 USD per year |
| [Instacart: online grocery shopping habits](projects/04-instacart-market-basket-eda) | When, how often and what do customers buy? | Weekly habit, 59% of items are reorders; product pairs with lift up to 17.5 for cart recommendations |
| [Ice: what makes a video game sell?](projects/06-ice-video-game-sales) | Where should the 2017 advertising campaign focus? | PS4 and Xbox One; critic scores track sales (Spearman 0.51), user scores do not |

## More projects

| Project | Topic | Result |
|---|---|---|
| [Film Junky Union: negative review detection](projects/16-imdb-review-sentiment) | NLP, text classification | F1 = 0.889 (95% CI: 0.885 to 0.894) with TF-IDF + logistic regression (target 0.85) |
| [Beta Bank: customer churn](projects/10-beta-bank-churn) | Imbalanced classification | F1 = 0.607, ROC AUC = 0.858; contacting the riskiest 20% of customers reaches 60% of churners |
| [Zyfra: gold recovery prediction](projects/12-zyfra-gold-recovery) | Regression with a custom metric (sMAPE) | LightGBM sMAPE 8.80% vs. 9.44% for the baseline; improvement confirmed with a block bootstrap |
| [Sure Tomorrow: ML for an insurer](projects/13-sure-tomorrow-insurance) | kNN, linear regression from scratch, data masking | kNN F1 = 0.955, but a one-line age rule does as well (0.971); obfuscation proven not to change predictions |
| [Megaline: plan recommendation](projects/09-megaline-plan-classifier) | Classification, model selection | Test accuracy 0.799 (95% CI: 0.770 to 0.830; target 0.75) |
| [Zuber: Chicago taxi rides and weather](projects/08-chicago-taxi-sql-hypothesis) | SQL results, hypothesis testing | Rain rides look 7.2 min longer, but the effect disappears after controlling for date and hour |
| [Music listening habits in two cities](projects/03-music-listening-habits) | Data cleaning with pandas | Weekly activity pattern differs by city (p = 2.5e-194), with a small effect size (Cramér's V = 0.12) |
| [Used-car listings dashboard](projects/07-used-cars-streamlit-app) | Streamlit web app | Interactive filters, indicators and Plotly charts |
| [Python fundamentals](fundamentals) | Plain Python | Data cleaning without libraries |

## Skills demonstrated

- **Data preparation:** cleaning, type conversion, missing values, explicit and implicit duplicates, joins across several tables, validation of business rules.
- **Analysis and statistics:** exploratory analysis, hypothesis testing (t-test, Levene, chi-squared, Mann-Whitney), regression with robust standard errors, bootstrapping (including cluster and block bootstrap), confidence intervals, effect sizes (Cohen's d, Cramér's V), market basket analysis (lift).
- **Machine learning:** classification and regression with scikit-learn, gradient boosting (LightGBM, CatBoost), class imbalance, time series forecasting with rolling-origin evaluation and prediction intervals, TF-IDF text classification, custom metrics, cumulative gains.
- **Good practice:** leakage audits and point-in-time features, automated data validation, train / validation / test splits, preprocessing inside pipelines, grouped and time-ordered cross-validation, naive and seasonal baselines, confidence intervals for test metrics, permutation importance on unseen data, error analysis by segment, stated limitations.
- **Communication:** business framing, charts with a purpose, conclusions and recommendations written for a non-technical reader.
- **Tools:** Python, pandas, NumPy, SciPy, scikit-learn, statsmodels, LightGBM, CatBoost, Matplotlib, seaborn, Plotly, Streamlit, Jupyter.

## Repository structure

```
projects/
    <project-name>/
        README.md        summary in English: question, approach, results
        notebook.ipynb   full analysis, saved with outputs
        images/          charts used in the README
fundamentals/            early plain-Python exercises
requirements.txt
```

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

The notebooks are saved with all their outputs, so they can be read on GitHub without running anything. To run one
again, place its course data files in a `data/` folder next to it: the datasets are not included here (see Notes).
Tested with Python 3.11.

## Tests

```bash
pip install -r requirements-dev.txt
pytest -m "not slow"    # about 10 seconds
pytest -m slow          # runs the notebooks again and compares the results with the saved ones
```

The fast tests check that every notebook was run in order and without errors and that the links work; GitHub Actions runs
them. The dashboard tests and the slow tests need the course data, so they are skipped when it is missing.

## Notes

- **Language:** the notebooks are written in Spanish, my native language; the READMEs are in English.
- **Data:** the datasets were provided by TripleTen for educational use, so they are not included in this repository. Each README describes the data it used.
- **Origin:** these projects started as guided assignments. For this portfolio I rewrote them with help from an AI coding assistant (Claude Code): removed the template text, fixed methodological issues such as data leakage and model selection on the test set, added executive summaries, data validation, baselines, confidence intervals and limitations, and re-ran everything.
- **License:** the code is released under the [MIT License](LICENSE).
