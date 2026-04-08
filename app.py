import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("superstore.csv")

# Convert date
df["Order Date"] = pd.to_datetime(df["Order Date"],errors="coerce")

# 🔹 Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# 🔹 Region-wise Sales
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure()
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Region")
plt.ylabel("")
plt.show()

# 🔹 Monthly Sales Trend
df["Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure()
monthly_sales.plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# 🔹 Profit by Category
profit_category = df.groupby("Category")["Profit"].sum()

plt.figure()
profit_category.plot(kind="bar")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.show()