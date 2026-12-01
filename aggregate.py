# ISM2411 Lab 15
# Jackson Thom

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
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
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