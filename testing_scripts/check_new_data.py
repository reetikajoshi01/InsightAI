import pandas as pd

file_path = "data/sales_candidate1.csv"

df = pd.read_csv(file_path, nrows=5)

print("Columns in New Dataset:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nTotal Columns:", len(df.columns))



df_full = pd.read_csv(file_path, low_memory=False)

print("\nTotal Records:", len(df_full))
print("Total Columns:", len(df_full.columns))