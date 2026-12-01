# Executive Business Brief: E-Commerce Sales & Customer Analysis

> **Data Source Note:** This analysis uses a **simulated (generated) 2025 e-commerce order dataset** (`n = 2,500` orders across `283` active customers and `4` product categories, generated reproducibly with `numpy.random.default_rng(42)`).

---

## Context
Management requested a full-year review of 2025 e-commerce sales performance to answer three key operational questions:
1. Which months and product categories generate the highest revenue and order volume?
2. How concentrated is total revenue among our top-spending customers (Pareto 80/20 analysis)?
3. What concrete, data-backed actions should the business take next to grow revenue and prevent customer churn?

---

## Key Findings
* **Strong Q4 Surge vs. February Slowdown:** Full-year revenue reached **$330,352.83** across **2,500 orders** (Average Order Value: **$132.14**). Revenue peaked in **December 2025 at $38,802.03** following a **+29.4% MoM surge in November ($37,010.33)**, making Q4 (**$104,423.13**) responsible for **31.6%** of annual sales. Conversely, **February 2025 was the weakest month at $20,599.28** (**-10.3% MoM**), before rebounding **+43.4%** in March (**$29,537.67**).
* **Electronics Dominates Revenue While Fashion Leads Volume:** **Electronics** generated **$170,660.32** (**51.7%** of total revenue) driven by the highest AOV (**$228.16** across 748 orders). **Fashion** ranked second in revenue at **$79,613.59** (**24.1%**) while leading all categories in order volume (**873 orders**; **$91.20** AOV), followed by **Home & Kitchen** (**$65,951.09**; **20.0%**) and **Books** (**$14,127.83**; **4.3%**).
* **High VIP Customer Concentration (Pareto Effect):** Out of **283 active customers**, the **top 10% (29 buyers) generated $147,867.08 (44.8% of total revenue)**, spending an average of **$5,098.86** per customer—more than **4.3x** the overall customer average (**$1,167.32**). Expanding to the **top 20% (57 buyers)** captures **$204,033.21 (61.8% of total revenue)**. Weekend days (**Saturday: $51,359.73**, **Sunday: $49,942.32**) also consistently outperformed weekdays.

---

## Recommendations
1. **Launch a VIP Loyalty & Early-Access Program for the Top 10% Buyers:** Prioritize retention of the **29 VIP customers** who bring **44.8% ($147,867.08)** of annual revenue by offering free express shipping, dedicated priority support, and early access to Q4 holiday inventory. Preventing churn in this cohort protects nearly half of total company revenue.
2. **Run a Targeted February Off-Peak Promotional Campaign:** Address the **February revenue trough ($20,599.28 vs. $27,529.40 monthly average)** by launching winter clearance bundles across **Fashion (873 orders)** and **Home & Kitchen ($127.32 AOV)** to lift February sales by **15%–20% (+$3,100 to +$4,100)**.
3. **Deploy Cross-Sell Bundles Between Fashion and Electronics:** Leverage Fashion's high purchase frequency (**873 orders**) and Electronics' high ticket value (**$228.16 AOV**) by recommending complementary tech accessories at checkout, aiming to lift overall AOV from **$132.14** toward **$145.00**.

---

## Next Steps
* **Weeks 1–2 (CRM Segmentation & Churn Alerts):** Tag the top 29 (top 10%) and top 57 (top 20%) customers in the CRM and configure automated inactivity alerts if any VIP buyer goes 45 days without a purchase.
* **Weeks 3–4 (Q1 Campaign & Cross-Sell Launch):** Finalize the February promotional calendar and A/B test automated post-checkout Electronics accessory recommendations for repeat Fashion buyers.
* **Ongoing Monthly Cadence:** Track MoM revenue growth (`pct_change`), category AOV, and top-decile retention rate at each monthly business review.
