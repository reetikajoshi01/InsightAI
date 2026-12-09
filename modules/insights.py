
import pandas as pd


def generate_business_insights(df):

    insights = []

    if df.empty:
        return []

    df = df.copy()

    df["Revenue"] = pd.to_numeric(
        df["Revenue"], errors="coerce"
    ).fillna(0)

    # 1. Country Analysis
    if "Country" in df.columns:

        country_sales = df.groupby("Country")["Revenue"].sum()

        if not country_sales.empty:

            best_country = country_sales.idxmax()
            best_revenue = country_sales.max()

            insights.append({
                "category": "Top Country",
                "title": "Highest Revenue Country",
                "insight": (
                    f"{best_country} generates the highest revenue "
                    f"of {best_revenue:,.2f}."
                )
            })

            lowest_country = country_sales.idxmin()

            insights.append({
                "category": "Country Analysis",
                "title": "Lowest Revenue Country",
                "insight": (
                    f"{lowest_country} has the lowest revenue "
                    "among selected countries."
                )
            })

    # 2. Product Analysis
    if "Description" in df.columns:

        product_sales = df.groupby("Description")["Revenue"].sum()

        if not product_sales.empty:

            best_product = product_sales.idxmax()

            insights.append({
                "category": "Product Analysis",
                "title": "Top Performing Product",
                "insight": (
                    f"{best_product} is the highest "
                    f"revenue-generating product."
                )
            })

    # 3. Monthly Analysis
    if "InvoiceDate" in df.columns:

        df["InvoiceDate"] = pd.to_datetime(
            df["InvoiceDate"], errors="coerce"
        )

        monthly_sales = (
            df.dropna(subset=["InvoiceDate"])
            .groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
            .sum()
        )

        if not monthly_sales.empty:

            best_month = monthly_sales.idxmax()

            insights.append({
                "category": "Monthly Analysis",
                "title": "Best Revenue Month",
                "insight": (
                    f"{best_month} recorded the highest monthly revenue."
                )
            })

    # 4. Profit Analysis
    if "Estimated_Profit" in df.columns:

        total_profit = pd.to_numeric(
            df["Estimated_Profit"], errors="coerce"
        ).fillna(0).sum()

        insights.append({
            "category": "Profit Analysis",
            "title": "Total Estimated Profit",
            "insight": (
                f"Total estimated profit is {total_profit:,.2f}."
            )
        })

    # 5. Business Recommendation
    if "Country" in df.columns and len(df["Country"].dropna().unique()) > 1:

        insights.append({
            "category": "Recommendation",
            "title": "Business Improvement",
            "insight": (
                "Review low-performing countries and analyse "
                "customer demand, pricing and marketing activities."
            )
        })

    return insights
