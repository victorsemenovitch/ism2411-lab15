import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar
import os

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
os.makedirs("charts", exist_ok=True)

# Exercise 1: Revenue by region

region = df.groupby("region")["revenue"].sum().reset_index()
region = region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region["region"], region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = region.iloc[0]
print(f"Q1: {top['region']} has the highest revenue at ${top['revenue']:,.2f}.")

# Exercise 2: Monthly revenue trend

df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum()
monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))
plt.plot(monthly.index, monthly.values, marker="o", color="green")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak = monthly.idxmax()
percent = (monthly.max() / monthly.mean() - 1) * 100

print(f"Q2: {calendar.month_name[peak]} had the highest revenue, {percent:.2f}% above average.")

# Exercises 3 and 5: Order size distribution using Seaborn

# Seaborn provides a cleaner appearance with less styling code.

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20, color="purple")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean = df["revenue"].mean()
median = df["revenue"].median()
skew = df["revenue"].skew()

print(f"Q3 Mean: ${mean:,.2f}")
print(f"Q3 Median: ${median:,.2f}")

if skew > 0.5:
    print("The distribution is right-skewed, so the median better represents a typical order.")
elif skew < -0.5:
    print("The distribution is left-skewed, so the median better represents a typical order.")
else:
    print("The distribution is approximately symmetric, so the mean and median are both useful.")

# Exercise 4: Which day of the week receives the most orders?

# A bar chart makes it easy to compare order counts across weekdays.

df["weekday"] = df["order_date"].dt.day_name()

days = list(calendar.day_name)
orders = df.groupby("weekday").size().reindex(days, fill_value=0)

plt.figure(figsize=(10, 5))
plt.bar(orders.index, orders.values, color="orange")
plt.title("Number of Orders by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print(f"Q4: {orders.idxmax()} has the most orders.")

# Exercise 6: Multiple aggregations

summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
)

summary["average_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
)

print("\nQ6: Regional Summary")
print(summary)

print("Most orders:", summary["order_count"].idxmax())
print("Highest average order value:", summary["average_order_value"].idxmax())

print("\nAll four charts saved successfully.")

# Exercise 1 Answer:
# South had the highest revenue at $603,707.36.

# Exercise 2 Answer:
# December had the highest revenue, 27.38% above average.

# Exercise 3 Answer:
# The distribution is right-skewed, so the median of
# $144.99 better represents a typical order than
# the mean of $409.70.

# Exercise 4 Answer:
# Monday had the most orders.

# Exercise 6 Answers:
# South had the most orders with 1,457 orders.
# North had the highest average order value at $453.63.