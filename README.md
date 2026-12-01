# Project 03: E-Commerce Customer Churn & Sales Trend Analysis

An end-to-end business intelligence and sales analytics project analyzing monthly revenue trends, product category performance, and Pareto customer value concentration.

> **Data Source Note:** All figures are derived from a **simulated (generated) 2025 e-commerce dataset** (`n = 2,500` orders across `283` active customers and `4` product categories, generated reproducibly using `numpy.random.default_rng(42)`).

## Repository Structure

```text
ecommerce-sales-trend-project/
├── data/
│   └── ecommerce_orders_2025.csv      # Generated 2025 e-commerce order dataset (2,500 rows)
├── notebooks/
│   └── sales_trend_analysis.ipynb     # Complete Jupyter/Colab analysis notebook
├── src/
│   └── sales_analysis.py              # Standalone Python script for full analysis
├── reports/
│   ├── business_brief.pdf             # One-page executive brief (PDF) for non-technical managers
│   └── business_brief.md              # Markdown version of the one-page business brief
├── images/
│   ├── 1_monthly_revenue_trend.png    # Monthly revenue & MoM growth chart (150 DPI)
│   ├── 2_category_performance.png     # Category revenue & Month x Category pivot heatmap (150 DPI)
│   └── 3_pareto_top_customers.png     # Customer cumulative revenue Pareto curve (150 DPI)
├── requirements.txt                   # Python dependencies
└── README.md                          # Project overview and usage guide
```

## Key Executive Metrics
* **Total Revenue:** **$330,352.83** across **2,500 orders** (AOV: **$132.14**)
* **Peak vs. Slowest Month:** **December 2025** led at **$38,802.03**, while **February 2025** was lowest at **$20,599.28**
* **Top Category:** **Electronics** drove **51.7%** of revenue (**$170,660.32**; **$228.16** AOV), while **Fashion** led order volume (**873 orders**)
* **Pareto Concentration:** The **top 10% of customers (29 buyers)** generated **44.8% ($147,867.08)** of total revenue

## Setup & Usage
```bash
pip install -r requirements.txt
python src/sales_analysis.py
```
