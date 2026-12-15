"""Generate the synthetic cafe sales dataset used by analyze.py.

The data is made up, not real customer data. It is seeded so the numbers in
the README stay the same every time you run it.

    python data/generate.py
"""
import random
from pathlib import Path

import pandas as pd

SEED = 7
START = "2026-01-01"
DAYS = 181

PRODUCTS = {
    "Espresso": (28, "Drinks"),
    "Latte": (45, "Drinks"),
    "Turkish Coffee": (32, "Drinks"),
    "Iced Coffee": (50, "Drinks"),
    "Croissant": (35, "Bakery"),
    "Cheesecake": (55, "Bakery"),
    "Chicken Sandwich": (70, "Food"),
    "Falafel Sandwich": (35, "Food"),
}

# how often each product shows up in an order
WEIGHTS = [0.14, 0.18, 0.10, 0.14, 0.11, 0.09, 0.14, 0.10]

# orders per hour of the day (open 8:00 to 22:00)
HOUR_WEIGHTS = {
    8: 3, 9: 6, 10: 7, 11: 9, 12: 11, 13: 10, 14: 8,
    15: 6, 16: 7, 17: 9, 18: 11, 19: 12, 20: 10, 21: 6, 22: 2,
}


def main() -> None:
    rng = random.Random(SEED)
    rows = []
    order_id = 1000
    dates = pd.date_range(START, periods=DAYS, freq="D")

    for date in dates:
        # weekends (Friday/Saturday in Egypt) are busier
        weekend = date.weekday() in (4, 5)
        base_orders = 34 if weekend else 22
        # a slow drift upward over the six months
        growth = 1 + (date.dayofyear / DAYS) * 0.25
        n_orders = max(5, int(rng.gauss(base_orders * growth, 4)))

        for _ in range(n_orders):
            order_id += 1
            hour = rng.choices(list(HOUR_WEIGHTS), weights=list(HOUR_WEIGHTS.values()))[0]
            n_items = rng.choices([1, 2, 3], weights=[0.62, 0.28, 0.10])[0]
            items = rng.choices(list(PRODUCTS), weights=WEIGHTS, k=n_items)
            payment = rng.choices(["Cash", "Card", "Wallet"], weights=[0.35, 0.45, 0.20])[0]
            for product in items:
                price, category = PRODUCTS[product]
                # small day to day price noise, rounded to 1 EGP
                price = round(price * rng.uniform(0.95, 1.08))
                rows.append(
                    {
                        "order_id": order_id,
                        "date": date.strftime("%Y-%m-%d"),
                        "hour": hour,
                        "product": product,
                        "category": category,
                        "quantity": 1,
                        "unit_price_egp": price,
                        "payment_method": payment,
                    }
                )

    out = Path(__file__).resolve().parent / "cafe_sales.csv"
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"wrote {out} with {len(rows)} rows")


if __name__ == "__main__":
    main()
