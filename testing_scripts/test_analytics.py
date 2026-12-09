from modules.analytics import (
    load_sales_data,
    calculate_kpis,
    monthly_revenue,
    top_products,
    country_revenue
)

df = load_sales_data("data/sales_candidates.csv")

print("\n========== INSIGHTAI KPI REPORT ==========")

kpis = calculate_kpis(df)

for name, value in kpis.items():
    print(f"{name}: {value}")

print("\n========== MONTHLY REVENUE ==========")
print(monthly_revenue(df).to_string(index=False))

print("\n========== TOP 5 PRODUCTS ==========")
print(top_products(df, 5).to_string(index=False))

print("\n========== TOP 5 COUNTRIES ==========")
print(country_revenue(df).head(5).to_string(index=False))