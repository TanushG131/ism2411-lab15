"""
ISM2411 Module 15 Lab — Aggregate & Chart — Capstone Warm-up
Run from the project folder with: python aggregate.py

Required folders:
    data/clean_sales.csv
    charts/
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Locate files relative to this script.
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "clean_sales.csv"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

# Load the cleaned Lab 14 dataset.
df = pd.read_csv(DATA_FILE)
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

print("Dataset shape:", df.shape)
print("\nFirst five rows:")
print(df.head())


# ============================================================
# EXERCISE 1 — Q1: Revenue by region
# Business question: Which region generated the most revenue?
# ============================================================

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nRevenue by region:")
print(region_revenue)

# Seaborn version of the required regional bar chart.
# The data is already grouped, so each bar represents total revenue.
plt.figure(figsize=(9, 5))
sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    hue="region",
    legend=False,
    errorbar=None
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(CHART_DIR / "q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: South generated the most revenue, $605,454.95.


# ============================================================
# EXERCISE 2 — Q2: Monthly revenue trend
# Business question: How did total revenue change month by month?
# ============================================================

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

print("\nMonthly revenue:")
print(monthly_revenue)

plt.figure(figsize=(10, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    linewidth=2
)
plt.title("Monthly Revenue Trend (2025)")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, alpha=0.25)
plt.tight_layout()
plt.savefig(CHART_DIR / "q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: December was the peak month at $199,684.11,
# which was 26.48% above the average monthly revenue.


# ============================================================
# EXERCISE 3 — Q3: Order size distribution
# Business question: What does a typical order's revenue look like?
# ============================================================

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(CHART_DIR / "q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"\nMedian order size: ${median_order:.2f}")
print(f"Mean order size: ${mean_order:.2f}")

# Finding: The distribution is right-skewed. A small number of
# unusually large orders pull the mean above the median, so the
# median is a better measure of a typical order in this dataset.


# ============================================================
# EXERCISE 4 — Q4: Revenue by product category
# Business question: Which product categories drive the most revenue?
# A bar chart is appropriate because it compares revenue across
# separate product categories.
# ============================================================

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nRevenue by product category:")
print(category_revenue)

plt.figure(figsize=(10, 5))
plt.bar(category_revenue["product_category"], category_revenue["revenue"])
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(CHART_DIR / "q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: Electronics generated the most category revenue,
# totaling $622,376.87.


# ============================================================
# EXERCISE 5 — Seaborn version
# Q1 above uses sns.barplot instead of matplotlib's plt.bar.
# Difference: Seaborn uses a DataFrame directly and has a clean
# default style, so the chart needs less formatting code.
# ============================================================


# ============================================================
# EXERCISE 6 — Multiple aggregations with .agg()
# Business question: Which region has the most orders and the
# highest average order value?
# ============================================================

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count")
    )
    .reset_index()
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nMultiple aggregations by region:")
print(region_summary)

# Finding: South has the most orders (1,465). North has the
# highest average order value ($454.00).


# ============================================================
# REFLECTION — Self-assessment
# ============================================================

# 1. The charts have clear titles and labeled axes, so a viewer can
# identify the main comparisons and trends quickly. The bar charts
# show category and region differences, the line chart shows the
# monthly pattern, and the histogram shows the distribution.
#
# 2. South generated $605,454.95, which is 28.61% above the average
# revenue across the four regions ($470,758.98). December generated
# $199,684.11, which is 26.48% above the average monthly revenue
# ($157,883.43). The median order was $144.99 and the mean was
# $409.32; the mean is much higher because the distribution is
# strongly right-skewed.
#
# 3. The most difficult part was connecting the grouped results to
# the correct chart and making sure the date column was converted
# to datetime before extracting the month. Practicing the workflow
# made it clearer how to summarize raw sales records and communicate
# the results with charts.
