"""
Project 03: E-Commerce Sales Trend & Customer Value Analysis
Generates/loads the 2025 e-commerce dataset, engineers date features, computes
monthly growth, category pivot tables, Pareto customer share, and saves charts.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns


def generate_ecommerce_data(seed: int = 42, n: int = 2500) -> pd.DataFrame:
    """Create a realistic simulated 2025 e-commerce order table."""
    rng = np.random.default_rng(seed)
    dates_pool = pd.date_range("2025-01-01", "2025-12-31", freq="D")

    month_weights = {
        1: 0.85, 2: 0.72, 3: 0.90, 4: 0.92, 5: 0.96, 6: 0.95,
        7: 0.98, 8: 1.00, 9: 1.02, 10: 1.12, 11: 1.35, 12: 1.45
    }
    day_probs = np.array([month_weights[d.month] for d in dates_pool])
    day_probs /= day_probs.sum()
    order_dates = rng.choice(dates_pool, size=n, p=day_probs)

    customer_ids = np.arange(1001, 1301)
    cust_weights = rng.pareto(a=1.6, size=len(customer_ids)) + 0.2
    cust_weights /= cust_weights.sum()
    assigned_customers = rng.choice(customer_ids, size=n, p=cust_weights)

    categories = ["Electronics", "Fashion", "Home & Kitchen", "Books"]
    cat_probs = [0.30, 0.35, 0.20, 0.15]
    assigned_categories = rng.choice(categories, size=n, p=cat_probs)

    cat_scales = {
        "Electronics": (2.4, 95.0),
        "Fashion": (2.2, 42.0),
        "Home & Kitchen": (2.3, 55.0),
        "Books": (2.5, 16.0),
    }
    amounts = np.array([round(rng.gamma(cat_scales[c][0], cat_scales[c][1]), 2) for c in assigned_categories])

    return pd.DataFrame({
        "order_id": [f"ORD-{10000 + i}" for i in range(n)],
        "order_date": pd.to_datetime(order_dates),
        "customer_id": assigned_customers,
        "category": assigned_categories,
        "amount": amounts
    }).sort_values("order_date").reset_index(drop=True)


def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("images", exist_ok=True)

    orders = generate_ecommerce_data()
    orders.to_csv("data/ecommerce_orders_2025.csv", index=False)

    print("Dataset Shape:", orders.shape)
    print("Missing Values:\n", orders.isna().sum())
    print("Duplicate Rows:", orders.duplicated().sum())

    # Feature engineering: date extraction
    orders["month"] = orders["order_date"].dt.to_period("M")
    orders["weekday"] = orders["order_date"].dt.day_name()
    orders["quarter"] = orders["order_date"].dt.to_period("Q")

    # Monthly trend & MoM growth
    monthly = orders.groupby("month")["amount"].sum()
    mom_growth = (monthly.pct_change() * 100).round(1)
    print("\n--- Monthly Revenue & MoM Growth (%) ---")
    print(pd.DataFrame({"Revenue": monthly.round(2), "MoM_Growth_%": mom_growth}))
    print(f"Best Month: {monthly.idxmax()} (${monthly.max():,.2f})")
    print(f"Worst Month: {monthly.idxmin()} (${monthly.min():,.2f})")

    # Category comparison & pivot table
    by_category = (
        orders.groupby("category")["amount"]
        .agg(total_revenue="sum", avg_order_value="mean", order_count="count")
        .sort_values("total_revenue", ascending=False)
    )
    print("\n--- Category Summary ---")
    print(by_category.round(2))

    pivot_month_cat = pd.pivot_table(
        orders, values="amount", index="month", columns="category", aggfunc="sum", fill_value=0
    )
    print("\n--- Month x Category Pivot Table ---")
    print(pivot_month_cat.round(2))

    # Pareto 80/20 top customer analysis
    spend = orders.groupby("customer_id")["amount"].sum().sort_values(ascending=False)
    top_10_n = max(1, int(np.ceil(len(spend) * 0.10)))
    top_10_share = spend.head(top_10_n).sum() / spend.sum()
    print(f"\nTop 10% of customers ({top_10_n} buyers) bring {top_10_share:.1%} of total revenue.")


if __name__ == "__main__":
    main()
