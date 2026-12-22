
import streamlit as st
import pandas as pd
import plotly.express as px
import os
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

st.set_page_config(
    page_title="Smart Retail Intelligence",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ AI-Powered Smart Retail Intelligence")
st.subheader("Sales Analytics | Customer Insights | Inventory Intelligence")

# Load dataset
df = pd.read_csv("data/cleaned_superstore.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Sidebar
st.sidebar.title("Dashboard Filters")

regions = ["All"] + sorted(df["Region"].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

# KPI Metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

st.markdown("## 📊 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")

st.divider()

# Sales by Category
st.markdown("## 📈 Sales Analysis")

category_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    title="Sales by Category"
)

st.plotly_chart(fig1, use_container_width=True)

# Monthly Sales Trend
monthly_sales = (
    filtered_df.groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

fig2 = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig2, use_container_width=True)

# Region Analysis
st.markdown("## 🌍 Regional Performance")

region_sales = filtered_df.groupby("Region")["Sales"].sum().reset_index()

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    title="Region-wise Sales Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# Product Analysis
st.markdown("## 🏆 Product Performance")

product_sales = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig4 = px.bar(
    product_sales,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Best-Selling Products"
)

st.plotly_chart(fig4, use_container_width=True)

# Customer Segmentation

# Customer Segmentation
st.markdown("## 👥 Customer Segmentation")

customer_data = filtered_df.groupby("Customer ID").agg({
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

if len(customer_data) >= 3:

    features = customer_data[
        ["Total Sales", "Total Profit", "Total Quantity", "Total Orders"]
    ]

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    customer_data["Cluster"] = kmeans.fit_predict(scaled_features)

    cluster_counts = (
        customer_data["Cluster"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    cluster_counts.columns = ["Cluster", "Customers"]

    fig5 = px.bar(
        cluster_counts,
        x="Cluster",
        y="Customers",
        title="Dynamic Customer Segment Distribution"
    )

    st.plotly_chart(fig5, use_container_width=True)

else:
    st.warning("Not enough customers for segmentation.")

# Inventory Analysis

# Inventory Analysis
st.markdown("## 📦 Inventory Intelligence")

inventory = filtered_df.groupby(
    ["Product ID", "Product Name"]
).agg({
    "Quantity": "sum",
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()

inventory = inventory.sort_values(
    "Quantity", ascending=False
)

if not inventory.empty:

    q75 = inventory["Quantity"].quantile(0.75)
    q25 = inventory["Quantity"].quantile(0.25)

    inventory["Stock Priority"] = "Medium"
    inventory.loc[inventory["Quantity"] >= q75, "Stock Priority"] = "High"
    inventory.loc[inventory["Quantity"] <= q25, "Stock Priority"] = "Low"

    st.markdown("### Top 10 High-Demand Products")
    st.dataframe(inventory.head(10), use_container_width=True)

    priority_counts = (
        inventory["Stock Priority"]
        .value_counts()
        .reset_index()
    )

    priority_counts.columns = ["Priority", "Products"]

    fig6 = px.pie(
        priority_counts,
        names="Priority",
        values="Products",
        title="Inventory Priority Distribution"
    )

    st.plotly_chart(fig6, use_container_width=True)

else:
    st.warning("No inventory data available for selected filters.")

# Sales Forecasting
st.markdown("## 🔮 Future Sales Forecast")

forecast_file = "reports/future_sales_forecast.csv"

if os.path.exists(forecast_file):
    forecast = pd.read_csv(forecast_file)
    st.dataframe(forecast, use_container_width=True)

    date_column = "Order Date" if "Order Date" in forecast.columns else forecast.columns[0]
    value_column = "Predicted Sales" if "Predicted Sales" in forecast.columns else forecast.columns[-1]

    fig7 = px.line(
        forecast,
        x=date_column,
        y=value_column,
        markers=True,
        title="Future Sales Prediction"
    )

    st.plotly_chart(fig7, use_container_width=True)
else:
    st.warning("Sales forecast report not found.")

st.divider()

st.caption("AI-Powered Smart Retail Intelligence & Sales Forecasting System")
st.caption("Developed using Python, Pandas, Scikit-learn and Streamlit")
