"""Exploratory data analysis on six months of cafe sales.

Run:  python analyze.py
Needs: pandas, matplotlib
Writes: output/eda_dashboard.png and output/summary.txt
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "cafe_sales.csv"
OUT = BASE / "output"

INK = "#1f2933"
ACCENT = "#c2410c"
SOFT = "#f4a261"


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA, parse_dates=["date"])
    df["revenue"] = df["quantity"] * df["unit_price_egp"]
    df["weekday"] = df["date"].dt.day_name()
    return df


def summarise(df: pd.DataFrame) -> str:
    orders = df.groupby("order_id")["revenue"].sum()
    daily = df.groupby("date")["revenue"].sum()
    by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    weekend = df["date"].dt.weekday.isin([4, 5])
    weekend_share = df.loc[weekend, "revenue"].sum() / df["revenue"].sum()

    lines = [
        "Cafe sales, Jan-Jun 2026 (synthetic data)",
        f"rows: {len(df):,}   orders: {df['order_id'].nunique():,}   days: {df['date'].nunique()}",
        f"total revenue: {df['revenue'].sum():,.0f} EGP",
        f"average order value: {orders.mean():.1f} EGP   median: {orders.median():.0f} EGP",
        f"best day: {daily.idxmax():%d %b %Y} with {daily.max():,.0f} EGP",
        f"top product: {by_product.index[0]} ({by_product.iloc[0]:,.0f} EGP, "
        f"{by_product.iloc[0] / df['revenue'].sum():.1%} of revenue)",
        f"top three products make up {by_product.head(3).sum() / df['revenue'].sum():.1%} of revenue",
        f"Friday+Saturday share of revenue: {weekend_share:.1%} (2 days out of 7)",
        f"busiest hour: {int(df.groupby('hour')['revenue'].sum().idxmax())}:00",
    ]
    return "\n".join(lines)


def plot(df: pd.DataFrame, path: Path) -> None:
    daily = df.groupby("date")["revenue"].sum()
    by_product = df.groupby("product")["revenue"].sum().sort_values()
    by_hour = df.groupby("hour")["revenue"].sum()
    per_day = df.groupby("date").agg(revenue=("revenue", "sum"),
                                     orders=("order_id", "nunique")).reset_index()
    per_day["weekend"] = per_day["date"].dt.weekday.isin([4, 5])
    orders_per_day = per_day.groupby("weekend")["orders"].mean()

    plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#cbd2d9",
                         "axes.axisbelow": True})
    fig, axes = plt.subplots(2, 2, figsize=(13, 8.5), constrained_layout=True)
    fig.suptitle("Cafe sales dashboard - six months, synthetic data", fontsize=15,
                 color=INK, weight="bold", x=0.01, ha="left")

    ax = axes[0, 0]
    ax.plot(daily.index, daily.values, color=SOFT, linewidth=1, alpha=0.8, label="daily")
    ax.plot(daily.index, daily.rolling(7).mean(), color=ACCENT, linewidth=2.4, label="7-day average")
    ax.set_title("Revenue per day", loc="left", color=INK)
    ax.set_ylabel("EGP")
    ax.legend(frameon=False, loc="upper left")
    ax.grid(axis="y", color="#eef1f4")

    ax = axes[0, 1]
    ax.barh(by_product.index, by_product.values, color=ACCENT)
    ax.set_title("Revenue by product", loc="left", color=INK)
    ax.set_xlabel("EGP")
    ax.grid(axis="x", color="#eef1f4")

    ax = axes[1, 0]
    ax.bar(by_hour.index, by_hour.values, color=ACCENT, width=0.75)
    ax.set_title("Revenue by hour of day", loc="left", color=INK)
    ax.set_xlabel("hour")
    ax.set_ylabel("EGP")
    ax.set_xticks(range(8, 23, 2))
    ax.grid(axis="y", color="#eef1f4")

    ax = axes[1, 1]
    labels = ["Mon-Thu", "Fri-Sat"]
    values = [orders_per_day[False], orders_per_day[True]]
    bars = ax.bar(labels, values, color=[SOFT, ACCENT], width=0.55)
    ax.set_title("Orders per day: weekdays vs weekend", loc="left", color=INK)
    ax.set_ylabel("orders per day")
    ax.set_ylim(0, max(values) * 1.25)
    ax.grid(axis="y", color="#eef1f4")
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + max(values) * 0.03,
                f"{value:.0f}", ha="center", color=INK, fontsize=10)

    fig.savefig(path, dpi=150, facecolor="white")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    df = load()
    report = summarise(df)
    print(report)
    (OUT / "summary.txt").write_text(report + "\n", encoding="utf-8")
    plot(df, OUT / "eda_dashboard.png")
    print(f"\nchart saved to {OUT / 'eda_dashboard.png'}")


if __name__ == "__main__":
    main()
