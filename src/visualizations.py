import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\cleaned_superstore.csv"

df = pd.read_csv(file_path)

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales Analysis")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

region_profit = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8, 5))
region_profit.plot(kind="bar")
plt.title("Region-wise Profit Analysis")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

product_sales = df.groupby("Product Name")["Sales"].sum()

top_10_products = product_sales.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))
top_10_products.sort_values().plot(kind="barh")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()
plt.show()


product_profit = df.groupby("Product Name")["Profit"].sum()

top_10_profit = product_profit.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))
top_10_profit.sort_values().plot(kind="barh")

plt.title("Top 10 Most Profitable Products")
plt.xlabel("Total Profit")
plt.ylabel("Product Name")
plt.tight_layout()
plt.show()


segment_sales = df.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(8, 5))
segment_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Customer Segment-wise Sales Distribution")
plt.ylabel("")

plt.tight_layout()
plt.show()


region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")

plt.title("Region-wise Sales Performance")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()


