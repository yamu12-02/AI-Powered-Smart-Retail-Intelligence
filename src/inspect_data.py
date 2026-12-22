import pandas as pd
file_path = r"C:\Users\yamun\OneDrive\文件\Desktop\SMART_RETAIL_INTELLIGENCE\data\Sample-Superstore.csv"
df = pd.read_csv(file_path, encoding="latin1")
print("DATASET LOADED SUCCESSFULLY")
print("\nFirst 5 Rows:")
print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\nDataset Information:")
df.info()

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\nUpdated Data Types:")
print(df[["Order Date", "Ship Date"]].dtypes)