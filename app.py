
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analytics import (
    load_sales_data,
    calculate_kpis,
    monthly_revenue,
    top_products,
    country_revenue
)

from modules.insights import generate_business_insights


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="InsightAI Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 InsightAI")
st.subheader(
    "Intelligent Business Analytics and Decision Support Platform"
)


# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

@st.cache_data
def get_data():
    return load_sales_data("data/sales_candidate1.csv")


try:

    df = get_data()

    # Prepare date column
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"],
        errors="coerce"
    )

    st.success("Sales dataset loaded successfully!")

    # --------------------------------------------------
    # SIDEBAR FILTERS
    # --------------------------------------------------

    st.sidebar.header("🔍 Dashboard Filters")

    # Country Filter
    countries = sorted(
        df["Country"].dropna().unique().tolist()
    )

    selected_countries = st.sidebar.multiselect(
        "Select Country",
        countries,
        default=countries
    )

    # Product Filter
    products_list = sorted(
        df["Description"].dropna().unique().tolist()
    )

    selected_products = st.sidebar.multiselect(
        "Select Products",
        products_list
    )

    # Date Filter
    valid_dates = df["InvoiceDate"].dropna()

    if valid_dates.empty:
        st.error("No valid invoice dates found in dataset.")
        st.stop()

    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    selected_dates = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    # --------------------------------------------------
    # APPLY FILTERS
    # --------------------------------------------------

    filtered_df = df[
        df["Country"].isin(selected_countries)
    ]

    if selected_products:
        filtered_df = filtered_df[
            filtered_df["Description"].isin(selected_products)
        ]

    if len(selected_dates) == 2:

        start_date, end_date = selected_dates

        filtered_df = filtered_df[
            (filtered_df["InvoiceDate"].dt.date >= start_date) &
            (filtered_df["InvoiceDate"].dt.date <= end_date)
        ]

    if filtered_df.empty:
        st.warning("No sales data found for selected filters.")
        st.stop()

    st.sidebar.success(
        f"{len(filtered_df):,} records selected"
    )

    # --------------------------------------------------
    # BUSINESS OVERVIEW
    # --------------------------------------------------

    kpis = calculate_kpis(filtered_df)

    st.header("📈 Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"{kpis['Total Revenue']:,.2f}"
    )

    col2.metric(
        "Units Sold",
        f"{kpis['Total Units Sold']:,}"
    )

    col3.metric(
        "Total Orders",
        f"{kpis['Total Invoices']:,}"
    )

    col4.metric(
        "Unique Products",
        f"{kpis['Unique Products']:,}"
    )

    st.divider()

    # --------------------------------------------------
    # ESTIMATED PROFIT ANALYSIS
    # --------------------------------------------------

    st.header("💰 Estimated Profit Analysis")

    total_cost = filtered_df["Estimated_Cost"].sum()

    total_profit = filtered_df["Estimated_Profit"].sum()

    profit_margin = (
        total_profit / kpis["Total Revenue"] * 100
        if kpis["Total Revenue"] else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Estimated Cost",
        f"{total_cost:,.2f}"
    )

    col2.metric(
        "Estimated Profit",
        f"{total_profit:,.2f}"
    )

    col3.metric(
        "Estimated Profit Margin",
        f"{profit_margin:.2f}%"
    )

    st.caption(
        "Note: Cost and profit values are estimates based on "
        "simulated cost percentages between 70% and 90%. "
        "They do not represent actual business costs or profits."
    )

    st.divider()

    # --------------------------------------------------
    # MONTHLY REVENUE ANALYSIS
    # --------------------------------------------------

    st.header("📅 Monthly Revenue Analysis")

    monthly_data = monthly_revenue(filtered_df)

    if not monthly_data.empty:

        fig_monthly = px.bar(
            monthly_data,
            x="Month",
            y="Revenue",
            title="Monthly Revenue",
            labels={
                "Month": "Month",
                "Revenue": "Revenue"
            }
        )

        st.plotly_chart(
            fig_monthly,
            use_container_width=True
        )

    else:
        st.info("Monthly revenue data is not available.")

    st.divider()

    # --------------------------------------------------
    # PRODUCT AND COUNTRY ANALYSIS
    # --------------------------------------------------

    st.header("🌍 Product and Country Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🏆 Top 10 Products")

        products_data = top_products(
            filtered_df,
            10
        )

        if not products_data.empty:

            fig_products = px.bar(
                products_data,
                x="Revenue",
                y="Description",
                orientation="h",
                title="Products by Revenue"
            )

            fig_products.update_layout(
                yaxis={
                    "categoryorder": "total ascending"
                }
            )

            st.plotly_chart(
                fig_products,
                use_container_width=True
            )

        else:
            st.info("No product data available.")

    with col2:

        st.subheader("🌎 Country-wise Revenue")

        countries_data = country_revenue(
            filtered_df
        ).head(10)

        if not countries_data.empty:

            fig_countries = px.bar(
                countries_data,
                x="Revenue",
                y="Country",
                orientation="h",
                title="Top 10 Countries by Revenue"
            )

            fig_countries.update_layout(
                yaxis={
                    "categoryorder": "total ascending"
                }
            )

            st.plotly_chart(
                fig_countries,
                use_container_width=True
            )

        else:
            st.info("No country data available.")

    st.divider()

    # --------------------------------------------------
    # AUTOMATIC BUSINESS INSIGHTS
    # --------------------------------------------------

    st.header("🤖 Automatic Business Insights")

    st.write(
        "InsightAI automatically analyses the selected sales data "
        "and generates meaningful business insights."
    )

    insights = generate_business_insights(
        filtered_df
    )

    if insights:

        for item in insights:

            with st.expander(
                f"💡 {item['title']}",
                expanded=True
            ):

                st.caption(
                    f"Category: {item['category']}"
                )

                st.write(
                    item["insight"]
                )

    else:
        st.info("No business insights available.")

    st.caption(
        "Insights are generated using Python-based "
        "rule-driven analytics."
    )

    st.divider()

    # --------------------------------------------------
    # SALES DATA PREVIEW
    # --------------------------------------------------

    st.header("📋 Sales Data Preview")

    st.write(
        f"Showing first 100 records out of "
        f"{len(filtered_df):,} filtered records."
    )

    st.dataframe(
        filtered_df.head(100),
        use_container_width=True
    )

    # --------------------------------------------------
    # DOWNLOAD FILTERED DATA
    # --------------------------------------------------

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Sales Data",
        data=csv_data,
        file_name="insightai_filtered_sales.csv",
        mime="text/csv"
    )

    st.divider()

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    st.caption(
        "InsightAI provides business analytics and decision "
        "support based on the uploaded sales data. "
        "Estimated financial values should not be treated "
        "as actual accounting figures."
    )


except Exception as e:

    st.error(
        f"Unable to load dashboard: {e}"
    )

    st.exception(e)
