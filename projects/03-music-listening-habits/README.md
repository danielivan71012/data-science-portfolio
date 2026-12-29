# Music listening habits in two cities

*Data cleaning · pandas basics*

## Business question

A music streaming service wants to know whether user activity changes with the day of the week and the city. This was my first pandas project; most of the work is data cleaning.

## Data

`music_project_en.csv`: about 65,000 track plays from Springfield and Shelbyville on Monday, Wednesday and Friday.

## Approach

1. Normalized column names, filled missing track, artist and genre values with `unknown`, and removed 3,826 duplicated rows.
2. Unified implicit duplicates in the genre column (`hip`, `hop`, `hip-hop` to `hiphop`).
3. Compared plays by city and day in absolute numbers and as a share of each city's plays, and tested independence with a chi-squared test, reporting the effect size (Cramér's V) and checking that the result holds counting one play per user.

## Results

- The data supports the hypothesis. In Springfield, Wednesday is the quietest day (26% of plays); in Shelbyville it is the busiest (38%), a gap of 12 percentage points (95% CI: 11.1 to 12.8).
- The chi-squared test rejects that both cities distribute their plays across days in the same way (p = 2.5e-194). The effect is real but small (Cramér's V = 0.12), and it holds when each user counts once.
- Springfield has 2.3 times more plays because it has more users: plays per user are almost the same (1.46 vs. 1.49).
- Tastes are similar: the same 10 genres make up the top 10 in both cities, with pop first.

![Plays by day and city](images/plays_by_day_city.png)

## Tools

pandas, SciPy, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
