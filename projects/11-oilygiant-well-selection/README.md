# OilyGiant: choosing where to drill 200 oil wells

*Regression · Bootstrap · Risk analysis*

## Business question

OilyGiant has a 100 million USD budget to develop 200 wells and three candidate regions. Which region gives the highest expected profit while keeping the probability of losing money below 2.5%?

## Data

Geological survey data for three regions (`geo_data_0/1/2.csv`): three anonymized features per well and its reserves in thousands of barrels.

## Approach

1. Trained one linear regression per region to predict reserves and measured its error on a hold-out set.
2. Simulated the real procedure: survey 500 points, drill the 200 with the highest predicted reserves, and compute profit from the *actual* reserves.
3. Repeated the simulation with bootstrapping to get the profit distribution, its 95% interval and the risk of loss for each region.
4. Stress-tested the decision: re-ran the simulation with 10,000 iterations and computed the minimum revenue per barrel at which each region still meets the risk limit.

## Results

| Region | Model RMSE | Mean profit | 95% interval | Risk of loss |
|---|---|---|---|---|
| 0 | 37.6 | 3.96 M USD | -1.11 to 9.10 M | 6.9% |
| **1** | **0.89** | **4.56 M USD** | **0.34 to 8.52 M** | **1.5%** |
| 2 | 40.0 | 4.04 M USD | -1.63 to 9.50 M | 7.6% |

- **Recommendation: Region 1.** It is the only region under the 2.5% risk limit, and it also has the highest mean profit.
- Regions 0 and 2 have higher average reserves, but the model cannot rank their wells reliably, so the selected wells are not the best ones. Model quality, not raw reserves, drives the decision.
- The risk estimate is stable (1.46% with 10,000 simulations), but the decision is **very sensitive to price**: Region 1 meets the risk limit only while revenue stays at or above 4,485 USD per thousand barrels, a 0.3% margin. Locking in the sale price, or lowering the cost per well, should come before the investment.

![Bootstrap profit distribution by region](images/bootstrap_profit.png)

## Tools

pandas, NumPy, scikit-learn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
