# Cafe sales - exploratory data analysis

A six-month sales export from a small cafe (synthetic data, see below), cleaned and
summarised in Python. The point of the project is to answer owner questions from a
raw transaction table: where the money comes from, which days and hours matter, and
which products carry the menu.

## What it shows

From 7,526 line items and 5,088 orders over 181 days:

- 338,876 EGP total revenue, average order 66.6 EGP (median 57 EGP)
- Chicken Sandwich alone brings 22.7% of revenue; the top three products bring 56.9%
- Friday and Saturday produce 38.4% of revenue from 2 days out of 7 (37 orders a day
  on average, against 24 on the other days)
- the busiest hour is 19:00, with a second smaller peak at 12:00-13:00

The chart `output/eda_dashboard.png` shows revenue per day with a 7-day average,
revenue by product, revenue by hour, and orders per day on weekdays vs the weekend.

## How to run

    pip install -r requirements.txt
    python analyze.py

It prints the summary, writes `output/summary.txt` and `output/eda_dashboard.png`.
No internet needed, no API key, takes a few seconds.

## Files

    analyze.py            the analysis and the chart
    data/generate.py      regenerates the dataset (seeded, same numbers every time)
    data/cafe_sales.csv   the dataset itself, committed so the project runs as-is
    output/summary.txt    the printed summary
    output/eda_dashboard.png

## About the data

The sales table is synthetic: generated with a fixed random seed to look like a real
cafe export (orders, hours, products, payment method, price noise, a slow upward
trend). It contains no real customer data. Swapping in a real export means keeping
the same columns: order_id, date, hour, product, category, quantity,
unit_price_egp, payment_method.

## What I would do next

- Add a simple forecast for daily revenue (moving average first, then a model).
- Add profit margin per product, which needs a cost column the export does not have.
- Break revenue down by payment method to see if wallet payments are growing.
