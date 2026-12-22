
import pandas as pd

file_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\cleaned_superstore.csv"

df = pd.read_csv(file_path)

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum().reset_index()

monthly_sales.columns = ["Month", "Sales"]

monthly_sales["Month"] = monthly_sales["Month"].astype(str)

print("MONTHLY SALES DATA")
print(monthly_sales)

print("\nTotal Months:", len(monthly_sales))


monthly_sales["Month_Date"] = pd.to_datetime(monthly_sales["Month"])

monthly_sales["Year"] = monthly_sales["Month_Date"].dt.year

monthly_sales["Month_Number"] = monthly_sales["Month_Date"].dt.month

print("\nMACHINE LEARNING FEATURES")
print(monthly_sales[["Year", "Month_Number", "Sales"]].head(10))


from sklearn.model_selection import train_test_split

X = monthly_sales[["Year", "Month_Number"]]

y = monthly_sales["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

print("\nTRAINING DATA SHAPE:", X_train.shape)

print("TESTING DATA SHAPE:", X_test.shape)


from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("\nMACHINE LEARNING MODEL TRAINED SUCCESSFULLY!")


y_pred = model.predict(X_test)

print("\nACTUAL SALES:")
print(y_test.values)

print("\nPREDICTED SALES:")
print(y_pred.round(2))


from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\nMODEL PERFORMANCE EVALUATION")

print("Mean Absolute Error:", round(mae, 2))

print("Mean Squared Error:", round(mse, 2))

print("Root Mean Squared Error:", round(rmse, 2))

print("R2 Score:", round(r2, 4))


import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.plot(y_test.values, marker="o", label="Actual Sales")

plt.plot(y_pred, marker="o", label="Predicted Sales")

plt.title("Actual vs Predicted Monthly Sales")

plt.xlabel("Test Months")
plt.ylabel("Sales")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


future_dates = pd.date_range(
    start=monthly_sales["Month_Date"].max() + pd.DateOffset(months=1),
    periods=6,
    freq="MS"
)

future_data = pd.DataFrame({
    "Year": future_dates.year,
    "Month_Number": future_dates.month
})

future_predictions = model.predict(future_data)

future_forecast = pd.DataFrame({
    "Month": future_dates.strftime("%Y-%m"),
    "Predicted Sales": future_predictions.round(2)
})

print("\nNEXT 6 MONTHS SALES FORECAST")
print(future_forecast)


plt.figure(figsize=(12, 6))

plt.plot(
    future_forecast["Month"],
    future_forecast["Predicted Sales"],
    marker="o"
)

plt.title("Future 6 Months Sales Forecast")

plt.xlabel("Month")
plt.ylabel("Predicted Sales")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()


import joblib

model_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\models\sales_forecasting_model.pkl"

joblib.dump(model, model_path)

print("\nML MODEL SAVED SUCCESSFULLY!")
print("Model Location:", model_path)


forecast_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\reports\future_sales_forecast.csv"

future_forecast.to_csv(forecast_path, index=False)

print("\nFUTURE SALES FORECAST SAVED SUCCESSFULLY!")
print("Saved Location:", forecast_path)
