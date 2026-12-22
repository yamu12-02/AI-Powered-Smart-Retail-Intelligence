
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned_superstore.csv")

# 1. Product-wise demand analysis
inventory = df.groupby(["Product ID", "Product Name"]).agg({
    "Quantity": "sum",
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()

inventory = inventory.sort_values("Quantity", ascending=False)

print("\n1. TOP 10 HIGH-DEMAND PRODUCTS")
print(inventory.head(10).to_string(index=False))

# 2. High-demand products
high_demand = inventory[
    inventory["Quantity"] >= inventory["Quantity"].quantile(0.75)
]

print("\n2. HIGH-DEMAND PRODUCT COUNT")
print(len(high_demand))

# 3. Low-demand products
low_demand = inventory[
    inventory["Quantity"] <= inventory["Quantity"].quantile(0.25)
]

print("\n3. LOW-DEMAND PRODUCT COUNT")
print(len(low_demand))

# 4. Stock priority recommendations
inventory["Stock Priority"] = "Medium"

inventory.loc[
    inventory["Quantity"] >= inventory["Quantity"].quantile(0.75),
    "Stock Priority"
] = "High"

inventory.loc[
    inventory["Quantity"] <= inventory["Quantity"].quantile(0.25),
    "Stock Priority"
] = "Low"

print("\n4. INVENTORY STOCK PRIORITY")
print(inventory["Stock Priority"].value_counts())

# 5. High-demand graph
top_demand = inventory.head(10)

plt.figure(figsize=(10, 6))
plt.barh(top_demand["Product Name"], top_demand["Quantity"])
plt.title("Top 10 High-Demand Products")
plt.xlabel("Total Quantity Sold")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# 6. Stock priority graph
priority_counts = inventory["Stock Priority"].value_counts()

plt.figure(figsize=(7, 5))
priority_counts.plot(kind="bar")
plt.title("Inventory Stock Priority Distribution")
plt.xlabel("Stock Priority")
plt.ylabel("Number of Products")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 7. Save inventory report
inventory.to_csv("reports/inventory_demand_analysis.csv", index=False)

print("\nINVENTORY ANALYSIS COMPLETED SUCCESSFULLY!")
print("Report saved: reports/inventory_demand_analysis.csv")
