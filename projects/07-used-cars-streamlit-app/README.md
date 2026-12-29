# Used-car listings: interactive Streamlit dashboard

*Web app · Streamlit · Plotly*

## What it does

A small web app to explore 51,525 used-car listings published in the United States between May 2018 and April 2019.
The user filters by vehicle type, condition and price range, and the indicators and charts update instantly:

- Number of listings, median price, median mileage and median days listed.
- Histogram of mileage.
- Scatter plot of mileage against price, colored by condition.
- Median price by vehicle type.
- A table with the filtered listings.

![Dashboard with all listings: indicators and mileage distribution](images/app_screenshot.png)

## Data

`data/vehicles_us.csv`: price, model year, model, condition, cylinders, fuel, mileage, transmission, type, color,
four-wheel drive, posting date and days listed. The file was provided by the course and is not included in this
repository; the app needs it in `data/` to run.

## How to run

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Implementation notes

- Data loading is cached with `st.cache_data`, so filters respond without reading the file again.
- The price slider stops at the 99th percentile to keep extreme prices from flattening the charts.
- The mileage charts stop at the 99th percentile (the top 1% are extreme values that would compress the axis).
- The scatter plot draws a random sample of at most 5,000 listings to stay responsive.
- The interface text is in Spanish.

## Tools

Python, pandas, Plotly Express, Streamlit
