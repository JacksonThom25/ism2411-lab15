# ISM2411 Lab 15
# Jackson Thom

# Self-Assessment
#
# 1. I think the charts are easy to understand because they
# have clear titles, labels, and appropriate chart types.
#
# 2. South generated $605,454.95 in revenue, which was
# 28.61% above the average across the four known regions.
# December generated $199,684.11 in revenue, which was
# 26.48% above the monthly average.
# The mean order size was $409.32, compared to a median
# of $144.99, suggesting a right-skewed distribution.
#
# 3. The hardest part was choosing the right chart for
# each question and interpreting the results in a way
# that would be useful to a business.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1: Revenue by region
# Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print("\nExercise 1")
print(region_revenue)

plt.figure(figsize=(8, 5))
# Exercise 5: Seaborn version
# Seaborn allows me to create a chart directly from the DataFrame.
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()
# The South region generated the most revenue at $605,454.95.

# Exercise 2: Monthly revenue trend
# Which month generates the most revenue?

df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum()

print("\nExercise 2")
print(monthly_revenue)

peak_month = monthly_revenue.idxmax()
average_revenue = monthly_revenue.mean()
percent_above = ((monthly_revenue.max() - average_revenue) / average_revenue) * 100

print("Peak month:", peak_month)
print("Average monthly revenue:", round(average_revenue, 2))
print("Percentage above average:", round(percent_above, 2))

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="steelblue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()
# December had the highest revenue at $199,684.11, which was 26.48% above the monthly average.

# Exercise 3: Order size distribution
# What does the distribution of order revenue look like?

print("\nExercise 3")
print("Median order size:", round(df["revenue"].median(), 2))
print("Mean order size:", round(df["revenue"].mean(), 2))

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="black")
plt.title("Order Revenue Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()
# The distribution appears right-skewed because the mean is $409.32
# and the median is $144.99. The median better represents a typical order.

# Exercise 4: Custom business question
# Which product category generates the most revenue?
# A horizontal bar chart makes it easy to compare product categories.

category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values()

print("\nExercise 4")
print(category_revenue)

plt.figure(figsize=(9, 5))
plt.barh(category_revenue.index, category_revenue.values, color="seagreen")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()
# Electronics generated the most revenue at $622,376.87.
# The business could prioritize keeping electronics in stock.

# Exercise 6: Multiple aggregations

print("\nExercise 6")

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary.round(2))

print("Most orders:", region_summary["order_count"].idxmax())
print("Highest average order value:", region_summary["average_order_value"].idxmax())
# South had the most orders with 1,465.
# North had the highest average order value at $454.00.