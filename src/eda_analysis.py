import pandas as pd

file_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\cleaned_superstore.csv"

df = pd.read_csv(file_path)

print("EXPLORATORY DATA ANALYSIS")

print("\n1. Total Sales:")
print(df["Sales"].sum())

print("\n2. Total Profit:")
print(df["Profit"].sum())

print("\n3. Total Orders:")
print(df["Order ID"].nunique())

print("\n4. Total Customers:")
print(df["Customer ID"].nunique())

print("\n5. Sales by Category:")
print(df.groupby("Category")["Sales"].sum())

print("\n6. Profit by Region:")
print(df.groupby("Region")["Profit"].sum())


print("\n7. Top 10 Best-Selling Products:")

product_sales = df.groupby("Product Name")["Sales"].sum()

top_products = product_sales.sort_values(ascending=False).head(10)

print(top_products)


print("\n8. Top 10 Most Profitable Products:")

product_profit = df.groupby("Product Name")["Profit"].sum()

top_profit_products = product_profit.sort_values(
    ascending=False
).head(10)

print(top_profit_products)


print("\n9. Sub-Category Sales Analysis:")

subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

subcategory_sales = subcategory_sales.sort_values(
    ascending=False
)

print(subcategory_sales)


print("\n10. Sub-Category Profit Analysis:")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

subcategory_profit = subcategory_profit.sort_values(
    ascending=False
)

print(subcategory_profit)


print("\n11. Customer Segment Sales Analysis:")

segment_sales = df.groupby("Segment")["Sales"].sum()

segment_sales = segment_sales.sort_values(
    ascending=False
)

print(segment_sales)


print("\n12. Customer Segment Profit Analysis:")

segment_profit = df.groupby("Segment")["Profit"].sum()

segment_profit = segment_profit.sort_values(
    ascending=False
)

print(segment_profit)


print("\n13. Discount Impact Analysis:")

discount_analysis = df.groupby("Discount").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print(discount_analysis)


print("\n14. Region-wise Sales Analysis:")

region_sales = df.groupby("Region")["Sales"].sum()

region_sales = region_sales.sort_values(
    ascending=False
)

print(region_sales)


print("\n15. Average Order Value:")

total_sales = df["Sales"].sum()

total_orders = df["Order ID"].nunique()

average_order_value = total_sales / total_orders

print("Average Order Value:", round(average_order_value, 2))


print("\n16. Quantity Analysis:")

total_quantity = df["Quantity"].sum()

average_quantity = df["Quantity"].mean()

print("Total Quantity Sold:", total_quantity)

print("Average Quantity per Order Item:", round(average_quantity, 2))


print("\n17. Year-wise Sales and Profit Analysis:")

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Year"] = df["Order Date"].dt.year

yearly_analysis = df.groupby("Year").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print(yearly_analysis)


print("\n18. Year-wise Sales Growth Analysis:")

yearly_sales = df.groupby("Year")["Sales"].sum()

sales_growth = yearly_sales.pct_change() * 100

print(sales_growth.round(2))


print("\n19. Shipping Mode Analysis:")

shipping_analysis = df.groupby("Ship Mode").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Order ID": "nunique"
})

shipping_analysis = shipping_analysis.sort_values(
    by="Sales", ascending=False
)

print(shipping_analysis)


print("\n20. Region-wise Customer Analysis:")

region_customers = df.groupby("Region")["Customer ID"].nunique()

region_customers = region_customers.sort_values(
    ascending=False
)

print(region_customers)


