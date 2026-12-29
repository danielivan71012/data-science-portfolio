# Megaline: which prepaid plan brings in more revenue?

*Data cleaning · Business analysis · Hypothesis testing*

## Business question

Megaline sells two prepaid plans, Surf and Ultimate. The commercial team wants to know which one generates more revenue per customer in order to adjust the advertising budget.

## Data

A sample of 500 customers and their 2018 activity: calls, text messages, web sessions, plan conditions and customer details (five CSV files).

## Approach

1. Aggregated usage per customer and month, applying the company's billing rules (each call rounded up to the minute; monthly data traffic rounded up to the gigabyte).
2. Computed monthly revenue per customer: plan fee plus overage charges, and verified the calculation by hand on one case.
3. Found that sign-up and cancellation dates are inconsistent with the activity logs (7,015 records after the cancellation date), so the analysis uses months with recorded activity and adds a sensitivity check.
4. Tested the differences with Levene's test followed by a two-sample t-test, both on customer-months and on one value per customer, and estimated the size of the difference with a bootstrap that resamples whole customers.

## Results

| Plan | Monthly fee | Mean monthly revenue | Median | Months with overage charges |
|---|---|---|---|---|
| Surf | 20 USD | 60.71 USD | 40.36 USD | 72.6% |
| Ultimate | 70 USD | 72.31 USD | 70.00 USD | 5.7% |

- **Ultimate brings in more revenue per customer**: 11.61 USD more per month (95% CI: 5.97 to 17.10), about 139 USD per customer per year. The difference is statistically significant (Welch's t-test, p = 3.2e-15; p = 5.7e-08 with one value per customer).
- Surf customers pay on average three times their plan fee. Almost all of the extra charge comes from data: 38.65 of the 40.71 USD paid above the fee.
- Usage is nearly identical in both plans (429 vs. 430 minutes and 16.7 vs. 17.3 GB per month), so customers do not pick a plan according to how much they consume.
- The New York-New Jersey area looks different from other regions on customer-months (p = 0.044), but not when each customer counts once (p = 0.48). The regional evidence is weak.
- The conclusion holds if idle months are billed at the plan fee only (Surf 48.24 USD vs. Ultimate 71.54 USD).

![Revenue distribution and revenue sources by plan](images/revenue_by_plan.png)

## Tools

pandas, NumPy, SciPy, seaborn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
