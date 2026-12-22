
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned_superstore.csv")

# 1. Top 10 products by sales
top_sales = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

print("\n1. TOP 10 PRODUCTS BY SALES")
print(top_sales.round(2))

# 2. Top 10 products by profit
top_profit = df.groupby("Product Name")["Profit"].sum().sort_values(ascending=False).head(10)

print("\n2. TOP 10 PRODUCTS BY PROFIT")
print(top_profit.round(2))

# 3. Category-wise performance
category_analysis = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
}).sort_values("Sales", ascending=False)

print("\n3. CATEGORY-WISE PRODUCT PERFORMANCE")
print(category_analysis.round(2))

# 4. Sub-category performance
subcategory_analysis = df.groupby("Sub-Category").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
}).sort_values("Sales", ascending=False)

print("\n4. SUB-CATEGORY PERFORMANCE")
print(subcategory_analysis.round(2))

# 5. Loss-making products
loss_products = df.groupby("Product Name")["Profit"].sum()
loss_products = loss_products[loss_products < 0].sort_values()

print("\n5. LOSS-MAKING PRODUCTS")
print(loss_products.head(10).round(2))

# 6. Top 10 sales graph
plt.figure(figsize=(10, 6))
top_sales.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.show()

# 7. Top 10 profit graph
plt.figure(figsize=(10, 6))
top_profit.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Profit")
plt.xlabel("Total Profit")
plt.tight_layout()
plt.show()

# 8. Category sales graph
plt.figure(figsize=(8, 5))
category_analysis["Sales"].plot(kind="bar")
plt.title("Category-wise Sales Performance")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 9. Save analysis results
top_sales.to_csv("reports/top_10_products_by_sales.csv")
top_profit.to_csv("reports/top_10_products_by_profit.csv")
category_analysis.to_csv("reports/category_product_analysis.csv")
subcategory_analysis.to_csv("reports/subcategory_product_analysis.csv")
loss_products.to_csv("reports/loss_making_products.csv")

print("\nPRODUCT ANALYSIS COMPLETED SUCCESSFULLY!")
print("All analysis reports saved in reports folder.")
