import pandas as pd

file_path = "data/sales_candidates.csv"

print("Loading dataset for quality analysis...")

df = pd.read_csv(file_path)

print("\n========== DATASET OVERVIEW ==========")

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")

print("Duplicate Rows:", df.duplicated().sum())

print("\n========== BUSINESS SUMMARY ==========")

print("Unique Products:", df["StockCode"].nunique())
print("Unique Countries:", df["Country"].nunique())
print("Unique Invoices:", df["InvoiceNo"].nunique())

print("\n========== REVENUE SUMMARY ==========")

print("Total Revenue:", round(df["Revenue"].sum(), 2))

print("\n========== DATA QUALITY FLAGS ==========")

print("Cancellation Records:", df["IsCancellation"].sum())
print("Non-positive Quantity Records:", df["NonPositiveQuantity"].sum())
print("Non-positive Unit Price Records:", df["NonPositiveUnitPrice"].sum())

print("\nAnalysis completed successfully!")