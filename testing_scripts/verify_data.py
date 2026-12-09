import pandas as pd

file_path = "data/sales_candidates.csv"

print("Loading dataset for verification...")

df = pd.read_csv(file_path, low_memory=False)

print("\n========== INVOICE CHECK ==========")

invoice_text = df["InvoiceNo"].astype(str).str.strip()

print("Invoice numbers starting with C:", invoice_text.str.upper().str.startswith("C").sum())

print("\n========== QUANTITY CHECK ==========")

print("Negative quantities:", (df["Quantity"] < 0).sum())
print("Zero quantities:", (df["Quantity"] == 0).sum())

print("\n========== UNIT PRICE CHECK ==========")

print("Negative prices:", (df["UnitPrice"] < 0).sum())
print("Zero prices:", (df["UnitPrice"] == 0).sum())

print("\n========== REVENUE CHECK ==========")

print("Revenue and TransactionValue mismatches:",
      (df["Revenue"].round(2) != df["TransactionValue"].round(2)).sum())

print("\n========== DATE CHECK ==========")

dates = pd.to_datetime(df["InvoiceDate"], errors="coerce")

print("Earliest date:", dates.min())
print("Latest date:", dates.max())
print("Invalid dates:", dates.isna().sum())

print("\n========== FLAG VERIFICATION ==========")

print("IsCancellation values:")
print(df["IsCancellation"].value_counts(dropna=False))

print("\nVerification completed!")