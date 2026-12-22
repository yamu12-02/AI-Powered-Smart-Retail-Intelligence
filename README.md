# AI-Powered Smart Retail Intelligence & Sales Forecasting System

## Project Overview
The AI-Powered Smart Retail Intelligence & Sales Forecasting System is a data science project designed to analyze retail sales data, understand customer purchasing behaviour, evaluate product performance, and generate sales forecasts.

The system provides an interactive dashboard using Streamlit to help users explore retail business performance.

## Objectives
- Analyze retail sales and profit.
- Identify top-performing and loss-making products.
- Understand customer purchasing behaviour.
- Perform customer segmentation using K-Means clustering.
- Analyze product demand and stock priority.
- Forecast future sales using Machine Learning.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Random Forest Regression
- K-Means Clustering
- Plotly
- Streamlit
- Joblib

## Project Features

### 1. Data Cleaning
- Missing value checking
- Duplicate checking
- Data type conversion
- Data preprocessing

### 2. Exploratory Data Analysis
- Total sales and profit analysis
- Category-wise analysis
- Region-wise analysis
- Product performance analysis
- Monthly and yearly sales trends

### 3. Sales Forecasting
- Random Forest Regression
- Monthly sales prediction
- Model evaluation
- Six-month historical-data-based forecast

### 4. Customer Segmentation
- Customer purchase analysis
- Feature scaling
- K-Means clustering
- Customer segment visualization

### 5. Product Performance Analysis
- Top-selling products
- Most profitable products
- Loss-making products
- Category and sub-category analysis

### 6. Inventory Intelligence
- Product demand analysis
- High-demand and low-demand identification
- Sales-based stock priority recommendations

### 7. Interactive Dashboard
- Business overview
- KPI metrics
- Interactive region and category filters
- Sales visualizations
- Customer segmentation
- Inventory intelligence
- Sales forecast visualization

## Dataset
Sample Superstore Dataset.

The dataset contains retail transaction details, including customer information, product details, order dates, sales, quantity, discounts and profit.

## Project Structure
```text
SMART_RETAIL_INTELLIGENCE/
│
├── data/
│   ├── Sample-Superstore.csv
│   └── cleaned_superstore.csv
│
├── models/
│   └── sales_forecasting_model.pkl
│
├── reports/
│   ├── customer_segmentation_results.csv
│   ├── inventory_demand_analysis.csv
│   └── future_sales_forecast.csv
│
├── src/
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── eda_analysis.py
│   ├── visualizations.py
│   ├── sales_forecasting.py
│   ├── customer_segmentation.py
│   ├── product_analysis.py
│   ├── inventory_analysis.py
│   └── dashboard.py
│
└── README.md
```

## How to Run the Project

1. Install the required Python libraries.
2. Open the project folder in VS Code.
3. Activate the virtual environment.
4. Run the Streamlit dashboard.

```bash
pip install pandas numpy matplotlib scikit-learn plotly streamlit joblib
python -m streamlit run src/dashboard.py
```

## Limitations
- Sales forecasting is based on historical Sample Superstore data.
- Inventory priority is based on sales quantity, not actual warehouse stock.
- Forecast results should not be treated as guaranteed future sales.

## Conclusion
This project demonstrates how Data Science and Machine Learning techniques can support retail business analysis, customer segmentation, product evaluation, demand analysis and sales forecasting through an interactive dashboard.

**Project Type:** Individual Data Science Project

**Domain:** Data Science, Machine Learning and Business Intelligence

## Dashboard Preview

![Smart Retail Dashboard](reports/dashboard_screenshot.png)