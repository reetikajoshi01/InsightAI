import pandas as pd

file_path = "data/sales_candidates.csv"

print("Loading InsightAI dataset...")

try:
    df = pd.read_csv(file_path, nrows=5)

    print("\nDataset loaded successfully!")
    print("\nFirst 5 rows:")
    print(df.to_string())

    print("\nColumn names:")
    print(df.columns.tolist())

except Exception as e:
    print("Error loading dataset:", e)