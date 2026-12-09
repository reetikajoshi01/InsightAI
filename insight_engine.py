
import pandas as pd


# ==========================================
# 1. LOAD AND VALIDATE SALES DATA
# ==========================================

def load_sales_data(file_path):
    df = pd.read_csv(file_path, low_memory=False)

    required_columns = [
        "InvoiceNo",
        "InvoiceDate",
        "Quantity",
        "UnitPrice",
        "CustomerID",
        "Country",
        "Description",
        "Revenue"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df["Revenue"] = pd.to_numeric(
        df["Revenue"], errors="coerce"
    )

    df = df.dropna(subset=["InvoiceDate", "Revenue"])

    return df


# ==========================================
# 2. GENERATE BUSINESS INSIGHTS
# ==========================================

def generate_business_insights(df):

    insights = []

    total_revenue = df["Revenue"].sum()

    # Highest revenue month
    monthly = (
        df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
        .sum()
        .sort_index()
    )

    best_month = monthly.idxmax()
    best_revenue = monthly.max()

    insights.append({
        "type": "Revenue Insight",
        "title": "Highest Revenue Month",
        "message": (
            f"{best_month} generated the highest revenue "
            f"of {best_revenue:,.2f}."
        ),
        "metric": round(float(best_revenue), 2),
        "period": str(best_month),
        "recommendation": (
            "Study the sales patterns and business activities "
            "during this month."
        )
    })

    # Top revenue country
    country_revenue = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    top_country = country_revenue.index[0]

    country_share = (
        country_revenue.iloc[0] / total_revenue
    ) * 100 if total_revenue > 0 else 0

    insights.append({
        "type": "Market Insight",
        "title": "Top Revenue Country",
        "message": (
            f"{top_country} contributes "
            f"{country_share:.2f}% of total revenue."
        ),
        "metric": round(float(country_share), 2),
        "period": "Entire dataset",
        "recommendation": (
            "Explore opportunities to expand sales "
            "in other countries."
        )
    })

    # Top revenue product
    product_revenue = (
        df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    product_revenue = product_revenue.dropna()

    if not product_revenue.empty:

        top_product = product_revenue.index[0]
        product_value = product_revenue.iloc[0]

        insights.append({
            "type": "Product Insight",
            "title": "Top Revenue Product",
            "message": (
                f"{top_product} generated revenue "
                f"of {product_value:,.2f}."
            ),
            "metric": round(float(product_value), 2),
            "period": "Entire dataset",
            "recommendation": (
                "Monitor product demand and inventory "
                "for high-performing products."
            )
        })

    return insights


# ==========================================
# 3. GENERATE MONTHLY TREND ALERTS
# ==========================================

def generate_trend_alerts(df):

    monthly = (
        df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
        .sum()
        .sort_index()
    )

    alerts = []

    for i in range(1, len(monthly)):

        previous = monthly.iloc[i - 1]
        current = monthly.iloc[i]

        if previous <= 0:
            continue

        change = ((current - previous) / previous) * 100

        if change <= -20:

            alerts.append({
                "type": "Trend Alert",
                "severity": "High",
                "period": str(monthly.index[i]),
                "message": (
                    f"Revenue decreased by {abs(change):.2f}% "
                    f"compared with {monthly.index[i - 1]}."
                ),
                "recommendation": (
                    "Investigate possible changes in sales volume, "
                    "product demand and customer activity."
                )
            })

    return alerts


# ==========================================
# 4. DETECT REVENUE ANOMALIES
# ==========================================

def detect_revenue_anomalies(df):

    monthly = (
        df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
        .sum()
        .sort_index()
    )

    q1 = monthly.quantile(0.25)
    q3 = monthly.quantile(0.75)

    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    anomalies = []

    for month, revenue in monthly.items():

        if revenue > upper_limit:
            status = "Unusually High"

        elif revenue < lower_limit:
            status = "Unusually Low"

        else:
            continue

        anomalies.append({
            "type": "Revenue Anomaly",
            "status": status,
            "period": str(month),
            "revenue": round(float(revenue), 2),
            "message": (
                f"{month} recorded {status.lower()} "
                f"revenue of {revenue:,.2f}."
            )
        })

    return anomalies


# ==========================================
# 5. CUSTOMER RFM ANALYSIS
# ==========================================

def generate_customer_recommendations(df):

    # Keep records with valid customer IDs
    customer_df = df.dropna(
        subset=["CustomerID"]
    ).copy()

    if customer_df.empty:
        return pd.DataFrame()

    # Reference date for recency calculation
    reference_date = (
        customer_df["InvoiceDate"].max()
        + pd.Timedelta(days=1)
    )

    # Calculate RFM values for each customer
    rfm = customer_df.groupby("CustomerID").agg(

        Recency=(
            "InvoiceDate",
            lambda x: (reference_date - x.max()).days
        ),

        Frequency=(
            "InvoiceNo",
            "nunique"
        ),

        Monetary=(
            "Revenue",
            "sum"
        )

    ).reset_index()

    if len(rfm) < 5:
        raise ValueError(
            "At least 5 customers are required for RFM scoring."
        )

    # Calculate RFM scores from 1 to 5
    # Higher recency score means a more recent purchase.

    rfm["R_Score"] = pd.qcut(
        rfm["Recency"].rank(method="first"),
        5,
        labels=[5, 4, 3, 2, 1]
    ).astype(int)

    rfm["F_Score"] = pd.qcut(
        rfm["Frequency"].rank(method="first"),
        5,
        labels=[1, 2, 3, 4, 5]
    ).astype(int)

    rfm["M_Score"] = pd.qcut(
        rfm["Monetary"].rank(method="first"),
        5,
        labels=[1, 2, 3, 4, 5]
    ).astype(int)

    # Assign customer segments
    def segment_customer(row):

        r = row["R_Score"]
        f = row["F_Score"]
        m = row["M_Score"]

        if r >= 4 and f >= 4 and m >= 4:
            return "Champions"

        elif r <= 2 and m >= 4:
            return "High Value At Risk"

        elif r <= 2 and f >= 3:
            return "At Risk"

        elif f >= 4 and r >= 3:
            return "Loyal Customers"

        elif r >= 4 and f == 1:
            return "Potential New Customers"

        elif r >= 4 and f <= 2:
            return "Recent Customers"

        else:
            return "Regular Customers"

    rfm["Segment"] = rfm.apply(
        segment_customer,
        axis=1
    )

    # Generate recommendations for each segment
    recommendations = {

        "Champions":
            "Reward top customers with exclusive loyalty benefits.",

        "Loyal Customers":
            "Encourage repeat purchases through loyalty offers.",

        "At Risk":
            "Send re-engagement campaigns to regain customer interest.",

        "High Value At Risk":
            "Prioritize personalized offers to retain valuable customers.",

        "Recent Customers":
            "Encourage a second purchase with introductory offers.",

        "Potential New Customers":
            "Recommend popular products to encourage further purchases.",

        "Regular Customers":
            "Suggest relevant products to increase customer engagement."
    }

    rfm["Recommendation"] = rfm["Segment"].map(
        recommendations
    )

    return rfm


# ==========================================
# 6. GENERATE ALL INSIGHTS
# ==========================================

def generate_all_insights(df):

    customer_recommendations = (
        generate_customer_recommendations(df)
    )

    return {

        "business_insights":
            generate_business_insights(df),

        "trend_alerts":
            generate_trend_alerts(df),

        "anomalies":
            detect_revenue_anomalies(df),

        "customer_recommendations":
            customer_recommendations
    }


# ==========================================
# 7. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    file_path = "data/sales_candidates.csv"

    try:

        print("\nLoading sales dataset...")

        df = load_sales_data(file_path)

        print("Dataset loaded successfully!")
        print(f"Total records: {len(df):,}")

        results = generate_all_insights(df)

        # Business insights
        print("\n========== BUSINESS INSIGHTS ==========")

        for item in results["business_insights"]:
            print("\nTitle:", item["title"])
            print("Message:", item["message"])
            print("Recommendation:", item["recommendation"])

        # Trend alerts
        print("\n========== TREND ALERTS ==========")

        for item in results["trend_alerts"]:
            print("\nSeverity:", item["severity"])
            print("Period:", item["period"])
            print("Message:", item["message"])
            print("Recommendation:", item["recommendation"])

        # Anomaly detection
        print("\n========== REVENUE ANOMALIES ==========")

        for item in results["anomalies"]:
            print("\nStatus:", item["status"])
            print("Period:", item["period"])
            print("Message:", item["message"])

        # Customer recommendations
        print("\n========== CUSTOMER RECOMMENDATIONS ==========")

        customer_df = results["customer_recommendations"]

        if not customer_df.empty:

            # Display customer segment counts
            print("\nCUSTOMER SEGMENT SUMMARY:")

            segment_counts = (
                customer_df["Segment"]
                .value_counts()
            )

            for segment, count in segment_counts.items():

                print(f"{segment}: {count} customers")

            # Display sample customer recommendations
            print("\nSAMPLE CUSTOMER RECOMMENDATIONS:")

            print(
                customer_df[
                    [
                        "CustomerID",
                        "Recency",
                        "Frequency",
                        "Monetary",
                        "Segment",
                        "Recommendation"
                    ]
                ].head(10).to_string(index=False)
            )

            # Save complete customer results
            customer_df.to_csv(
                "customer_recommendations.csv",
                index=False
            )

            print(
                "\nComplete customer recommendations "
                "saved to customer_recommendations.csv"
            )

        else:

            print("No valid customer records found.")

        print("\n========== INSIGHT ENGINE COMPLETED ==========")

    except Exception as e:

        print("\nError:", e)
