# 📦 Amazon Sales Dashboard

**Real Dataset &nbsp;|&nbsp; Python (Pandas, Matplotlib) &nbsp;|&nbsp; SQL &nbsp;|&nbsp; Data Cleaning & EDA**

An exploratory data analysis project on a real Amazon India seller export, covering data cleaning of a genuinely messy real-world dataset, KPI calculation, and business-insight visualizations.

## 📁 Dataset

**Source:** [Amazon Sale Report](https://github.com/shivamverma26/Amazon_Sales_Analysis) — a publicly available, widely-used real Amazon India marketplace order export (~129,000 raw order rows, March–June 2022).

**Columns:** Order ID, Date, Status, Fulfilment, Sales Channel, ship-service-level, Category, Size, Courier Status, Qty, currency, Amount, ship-city, ship-state, ship-postal-code, ship-country, B2B.

## 🧹 Data Cleaning

This is genuine real-world data with real messiness:

- Dropped columns that were entirely or almost entirely empty (`New`, `PendingS`, `fulfilled-by` — 70% null)
- Parsed `Date` from its raw `MM-DD-YY` string format into proper datetime
- Filled missing `Amount` (7,800 rows, mostly Cancelled orders with no charge) with 0, and **excluded Cancelled orders from all revenue KPIs** so cancellations don't distort the numbers
- Dropped 35 rows with no shipping state on file
- Standardized `ship-state` casing (mixed case → Title Case)
- Removed 956 exact duplicate rows
- Exported a cleaned dataset to `data/amazon_cleaned.csv`

## 📊 Key Metrics (computed from the real, cleaned data)

| Metric | Value |
|---|---|
| Total Orders | 120,201 |
| Total Revenue (excl. cancellations) | ₹71,278,968 |
| Average Order Value | ₹663.76 |
| Cancellation Rate | 14.1% |
| B2B Order Share | 0.7% |
| Top Category | T-shirt (₹35,607,019) |
| Top State by Revenue | Maharashtra (₹12,159,812) |

![Revenue by Category](charts/revenue_by_category.png)
![Order Status Breakdown](charts/order_status_breakdown.png)
![Monthly Revenue Trend](charts/monthly_revenue_trend.png)
![Top 10 States](charts/top_10_states.png)
![B2B vs B2C](charts/b2b_vs_b2c.png)
![Fulfilment Method](charts/fulfilment_method.png)

## 💡 Insights

- **T-shirts and Shirts dominate revenue**, together accounting for the large majority of sales — apparel is clearly the core of this catalog.
- A **14.1% cancellation rate** represents meaningful lost/at-risk revenue; worth investigating by category and fulfilment method for root causes.
- **Maharashtra, Karnataka, and Tamil Nadu** lead in state-level revenue, consistent with major metro concentration (Mumbai, Bengaluru, Chennai).
- The business is **overwhelmingly B2C (99.3%)** — B2B is a negligible channel today, representing a potential growth avenue if pursued deliberately.
- **Merchant-fulfilled ("Easy Ship") orders** make up a large share of volume alongside Amazon-fulfilled orders — useful for evaluating fulfilment cost/reliability tradeoffs.

## 🗂️ Repository Structure
```
amazon-sales-dashboard/
├── data/
│   ├── amazon_sale_report.csv     # raw dataset (real, as downloaded, ~129K rows)
│   └── amazon_cleaned.csv         # cleaned dataset (output of the script)
├── sql/
│   └── 01_schema_and_queries.sql  # schema + 10 business analysis queries
├── python/
│   └── clean_and_analyze.py       # cleaning + EDA + chart generation
├── charts/                        # output PNG charts
├── docs/
│   └── data_dictionary.md
└── README.md
```

## ▶️ How to Reproduce
```bash
cd python
pip install pandas matplotlib
python clean_and_analyze.py
```
This regenerates `data/amazon_cleaned.csv` and all charts in `/charts` from the raw CSV.

For SQL: run `sql/01_schema_and_queries.sql` against the cleaned CSV loaded into any RDBMS (PostgreSQL syntax used; minor tweaks for MySQL/SQL Server).

## 📎 Note on Data Size
The raw file is ~19MB (~129K rows), which is large for a GitHub repo but well within GitHub's file size limits (100MB). If you want a lighter repo, you can commit only `amazon_cleaned.csv` and regenerate the raw file via the source link above.
