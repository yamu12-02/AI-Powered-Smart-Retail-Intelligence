import pandas as pd

file_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\Sample-Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

df = df.drop_duplicates()

df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df = df.dropna(subset=["Sales", "Profit", "Quantity"])

df.to_csv(r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\cleaned_superstore.csv", index=False)

print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("Cleaned Dataset Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())