# Zuber: taxi rides in Chicago and the effect of weather

*SQL results · Exploratory analysis · Hypothesis testing*

## Business question

Zuber, a ride-sharing company launching in Chicago, wants to understand competitors and passenger preferences, and to test whether rain changes the duration of rides from the Loop to O'Hare International Airport.

## Data

Three CSV files produced by SQL queries on a database of Chicago taxi rides and hourly weather records (November 2017). The queries were run on the course platform and are not part of this notebook.

## Approach

1. Ranked taxi companies by number of rides and neighborhoods by average drop-offs.
2. Removed physically impossible rides (under 10 minutes for a 27 km route) and documented the decision about repeated rows.
3. Tested the hypothesis with Levene's test and a two-sample t-test, then checked that the result holds without repeated rows, on the raw data and with a Mann-Whitney test.
4. Estimated the rain effect with regressions with robust (HC3) standard errors, controlling for departure hour and date.

## Results

- The market is concentrated: Flash Cab made 19,558 rides in two days (14% of the total) and the top 10 companies account for 72%.
- Loop, River North, Streeterville and West Loop receive 57% of drop-offs.
- On rainy Saturdays the ride took **40.8 minutes on average, against 33.6 minutes** in good weather: 7.2 minutes longer (p = 1.4e-12).
- **But the gap is not all due to rain.** Comparing rides at the same hour, it drops to 4.4 minutes (95% CI: 3.0 to 5.8); comparing rides on the same day and hour, it is -1.0 minutes (95% CI: -2.8 to 0.8). The rainy Saturdays were slow overall, and with only two of them the effect cannot be attributed to rain.
- Recommendation: treat rainy days as slow days when estimating airport times, without a rain surcharge until there is more data.

![Ride duration by weather](images/duration_by_weather.png)

![Top 10 taxi companies](images/top_companies.png)

## Tools

pandas, SciPy, seaborn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
