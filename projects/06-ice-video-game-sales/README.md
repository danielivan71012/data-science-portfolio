# Ice: what makes a video game sell?

*Exploratory data analysis · Hypothesis testing*

## Business question

The online store Ice sells video games worldwide. Using historical data up to 2016, identify the patterns that determine whether a game succeeds, in order to plan the 2017 advertising campaign.

## Data

`games.csv`: sales by region, platform, genre, critic and user scores, and ESRB rating for games released up to 2016.

## Approach

1. Cleaned types and missing values (including the `tbd` user scores) and computed total sales.
2. Studied platform life cycles to choose a relevant period (2013-2016) instead of using all the history.
3. Compared platforms, genres and the effect of reviews on sales, and built a user profile for North America, Europe and Japan.
4. Tested two hypotheses about user scores with Levene's test and a t-test, reporting confidence intervals and effect sizes.

## Results

- **Platforms:** PS4 and Xbox One are the only platforms whose sales grew between 2013 and 2015; together they account for 473 million USD in 2013-2016. A retired platform lived a median of 8 years.
- **Genres:** Action has the highest total sales, but Shooter has the best median sales per game.
- **Reviews:** critic scores correlate with sales on PS4 (Spearman 0.51, 95% CI: 0.41 to 0.60); user scores do not (-0.03, 95% CI: -0.15 to 0.10).
- **Regions:** North America and Europe share preferences; Japan needs a separate campaign focused on handheld consoles and role-playing games.
- **Hypotheses (alpha = 0.05):** Xbox One vs. PC user scores: p = 0.148, difference of 0.25 points (95% CI: -0.09 to 0.59), no evidence of a difference. Action vs. Sports: p = 1.45e-20, Action is rated 1.60 points higher (95% CI: 1.29 to 1.91; Cohen's d = 1.08, a large effect).

![Annual sales by platform, 2013-2016](images/recent_platforms.png)

![Regional user profiles](images/regional_profiles.png)

## Tools

pandas, SciPy, seaborn, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
