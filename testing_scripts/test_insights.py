from modules.analytics import load_sales_data
from modules.insights import generate_business_insights

df = load_sales_data("data/sales_candidate1.csv")

results = generate_business_insights(df)

print("\n========== INSIGHTAI BUSINESS INSIGHTS ==========\n")

for item in results:
    print("Category:", item["category"])
    print("Title:", item["title"])
    print("Insight:", item["insight"])
    print("-" * 60)