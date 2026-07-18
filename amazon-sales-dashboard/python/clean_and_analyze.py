"""
clean_and_analyze.py — Amazon Sales Dashboard
Real dataset: Amazon Sale Report.csv (~129,000 order rows, Indian Amazon
seller export covering Mar-Jun 2022)
Source: https://github.com/shivamverma26/Amazon_Sales_Analysis
(the widely-used public "Amazon Sale Report" dataset)

Steps: load -> clean -> EDA -> KPIs -> charts -> cleaned CSV export
"""
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.dpi"] = 110
plt.style.use("seaborn-v0_8-whitegrid")

RAW = "../data/amazon_sale_report.csv"
CHARTS = "../charts"

df = pd.read_csv(RAW, low_memory=False)

# ---------------------------------------------------------------------------
# 1. CLEANING
# ---------------------------------------------------------------------------
print("Raw shape:", df.shape)
print("Missing values before cleaning:\n", df.isna().sum()[df.isna().sum() > 0])

# Drop columns that are entirely (or almost entirely) empty / not useful
df = df.drop(columns=["New", "PendingS", "index", "fulfilled-by"], errors="ignore")

# Parse date (format is MM-DD-YY in the raw export)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")

# Amount is null mainly for Cancelled orders with no charge — keep as 0 for
# revenue calculations but retain the row for order-volume/status analysis
df["Amount"] = df["Amount"].fillna(0)

# Drop rows with no usable ship-state (35 rows, negligible)
df = df.dropna(subset=["ship-state"])

# Standardize state name casing/whitespace
df["ship-state"] = df["ship-state"].str.strip().str.title()

# Remove exact duplicate rows
before = len(df)
df = df.drop_duplicates()
print(f"Dropped {before - len(df)} duplicate rows")

print("\nMissing values after cleaning:\n", df.isna().sum()[df.isna().sum() > 0])

df.to_csv("../data/amazon_cleaned.csv", index=False)

# Revenue-relevant subset: exclude Cancelled orders from revenue KPIs
# (cancelled orders have $0 amount and shouldn't count as sales)
delivered = df[~df["Status"].str.contains("Cancelled", case=False, na=False)]

# ---------------------------------------------------------------------------
# 2. KEY METRICS
# ---------------------------------------------------------------------------
total_orders = df["Order ID"].nunique()
total_revenue = delivered["Amount"].sum()
avg_order_value = delivered.loc[delivered["Amount"] > 0, "Amount"].mean()
cancel_rate = (df["Status"].str.contains("Cancelled", case=False, na=False)).mean()
b2b_rate = df["B2B"].mean()

print("\n" + "=" * 55)
print("KEY METRICS")
print("=" * 55)
print(f"Total Orders:        {total_orders:,}")
print(f"Total Revenue:       Rs. {total_revenue:,.2f}")
print(f"Avg Order Value:     Rs. {avg_order_value:,.2f}")
print(f"Cancellation Rate:   {cancel_rate:.1%}")
print(f"B2B Order Share:     {b2b_rate:.1%}")

# ---------------------------------------------------------------------------
# 3. CHARTS
# ---------------------------------------------------------------------------

# Revenue by Category
cat_rev = delivered.groupby("Category")["Amount"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5))
cat_rev.sort_values().plot(kind="barh", ax=ax, color="#2E86AB")
ax.set_xlabel("Revenue (Rs. )"); ax.set_title("Revenue by Product Category")
plt.tight_layout(); plt.savefig(f"{CHARTS}/revenue_by_category.png"); plt.close()
print(f"\nTop category: {cat_rev.index[0]} (Rs. {cat_rev.iloc[0]:,.0f})")

# Order Status breakdown
status_counts = df["Status"].value_counts().head(8)
fig, ax = plt.subplots(figsize=(9, 6))
status_counts.sort_values().plot(kind="barh", ax=ax, color="#F18F01")
ax.set_xlabel("Number of Orders"); ax.set_title("Order Status Breakdown (Top 8)")
plt.tight_layout(); plt.savefig(f"{CHARTS}/order_status_breakdown.png"); plt.close()

# Monthly sales trend
monthly = delivered.dropna(subset=["Date"]).set_index("Date").resample("MS")["Amount"].sum()
fig, ax = plt.subplots(figsize=(9, 5))
monthly.plot(ax=ax, marker="o", color="#A23B72")
ax.set_ylabel("Revenue (Rs. )"); ax.set_title("Monthly Revenue Trend")
plt.tight_layout(); plt.savefig(f"{CHARTS}/monthly_revenue_trend.png"); plt.close()

# Top 10 states by revenue
state_rev = delivered.groupby("ship-state")["Amount"].sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(8, 6))
state_rev.sort_values().plot(kind="barh", ax=ax, color="#3B1F2B")
ax.set_xlabel("Revenue (Rs. )"); ax.set_title("Top 10 States by Revenue")
plt.tight_layout(); plt.savefig(f"{CHARTS}/top_10_states.png"); plt.close()
print(f"Top state: {state_rev.index[0]} (Rs. {state_rev.iloc[0]:,.0f})")

# B2B vs B2C revenue split
b2b_rev = delivered.groupby("B2B")["Amount"].sum()
b2b_rev.index = ["B2C", "B2B"]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(b2b_rev, labels=b2b_rev.index, autopct="%1.1f%%",
       colors=["#2E86AB", "#C1121F"], startangle=90, wedgeprops=dict(width=0.45))
ax.set_title("Revenue Split: B2B vs B2C")
plt.tight_layout(); plt.savefig(f"{CHARTS}/b2b_vs_b2c.png"); plt.close()

# Fulfilment method comparison
fulfil_counts = df["Fulfilment"].value_counts()
fig, ax = plt.subplots(figsize=(6, 5))
fulfil_counts.plot(kind="bar", ax=ax, color="#F18F01")
ax.set_ylabel("Orders"); ax.set_title("Orders by Fulfilment Method")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(f"{CHARTS}/fulfilment_method.png"); plt.close()

print("\nCharts saved to ../charts/")
print("Cleaned dataset saved to ../data/amazon_cleaned.csv")
