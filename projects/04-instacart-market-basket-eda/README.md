# Instacart: how do customers buy groceries online?

*Data cleaning · Exploratory data analysis*

## Business question

Describe the shopping habits of Instacart customers: when they order, how often they come back, how much they buy and which products they buy again and again.

## Data

Five related tables: about 479,000 orders, 4.5 million order lines, and the product, aisle and department catalogues. The data is a reduced version of Instacart's 2017 public dataset with missing values and duplicates added for practice.

> **Note:** the data files are not included in this repository. They are the course-provided version, derived from the public Instacart Market Basket Analysis dataset.

## Approach

1. Investigated each data-quality problem before fixing it: the 15 duplicated orders all share the same day and hour (a system glitch); the 1,258 unnamed products belong to the `missing` aisle; missing days-since-prior-order values are all first orders; and the cart position stops being recorded after item 64.
2. Analyzed order timing, time between orders, basket size and product popularity.
3. Computed reorder rates per product (only for products with at least 1,000 orders), per department and per customer.
4. Ran a market basket analysis on the 100 best-selling products: co-occurrence and lift for every pair bought together in at least 300 orders.

## Results

- 72% of orders are placed between 9:00 and 17:59, with the peak at 10:00. Sunday and Monday are the busiest days.
- Grocery shopping is a weekly habit: half of the orders arrive within 7 days of the previous one, with a clear spike at exactly 7 days.
- A typical order has 8 items (mean 10.1); 62% of orders have 10 items or fewer.
- 19 of the 20 best-selling products are fresh produce and 15 are organic. Bananas lead with 66,050 orders.
- 59% of items sold are reorders, and 19 of the 20 most reordered products are also in the top 20 best sellers.
- Products bought together follow clear patterns: sparkling water flavors appear together up to 17.5 times more often than chance, and cilantro with jalapeño 9.6 times. These pairs are a direct input for cart recommendations.

![Orders by hour of day](images/orders_by_hour.png)

![Reorder rate by department](images/reorder_by_department.png)

## Tools

pandas, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
