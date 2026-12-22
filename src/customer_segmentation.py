
import pandas as pd

file_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\cleaned_superstore.csv"

df = pd.read_csv(file_path)

customer_data = df.groupby("Customer ID").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum",
    "Order ID": "nunique"
}).reset_index()

customer_data.columns = [
    "Customer ID",
    "Total Sales",
    "Total Profit",
    "Total Quantity",
    "Total Orders"
]

print("CUSTOMER BEHAVIOUR ANALYSIS")

print("\nFirst 10 Customers:")
print(customer_data.head(10))

print("\nTotal Customers:", len(customer_data))


from sklearn.preprocessing import StandardScaler

features = customer_data[
    ["Total Sales", "Total Profit", "Total Quantity", "Total Orders"]
]

scaler = StandardScaler()

scaled_features = scaler.fit_transform(features)

print("\nCUSTOMER DATA SCALING COMPLETED")

print("\nScaled Data:")
print(scaled_features[:10])


import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

inertia_values = []

for k in range(1, 11):
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(scaled_features)

    inertia_values.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))

plt.plot(range(1, 11), inertia_values, marker="o")

plt.title("Elbow Method for Optimal Customer Segmentation")
plt.xlabel("Number of Clusters")
plt.ylabel("Inertia")
plt.xticks(range(1, 11))
plt.grid(True)

plt.tight_layout()
plt.show()


kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

customer_data["Cluster"] = kmeans.fit_predict(
    scaled_features
)

print("\nCUSTOMER SEGMENTATION COMPLETED")

print("\nCustomer Cluster Distribution:")
print(customer_data["Cluster"].value_counts().sort_index())


print("\nCUSTOMER SEGMENT PROFILE")

segment_profile = customer_data.groupby("Cluster").agg({
    "Total Sales": "mean",
    "Total Profit": "mean",
    "Total Quantity": "mean",
    "Total Orders": "mean"
}).round(2)

print(segment_profile)

cluster_counts = customer_data["Cluster"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
cluster_counts.plot(kind="bar")

plt.title("Customer Segmentation Distribution")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

output_path = "reports/customer_segmentation_results.csv"

customer_data.to_csv(output_path, index=False)

print("\nCUSTOMER SEGMENTATION RESULTS SAVED SUCCESSFULLY!")
print("Saved Location:", output_path)