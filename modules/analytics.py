
import pandas as pd


# Load Sales Dataset
def load_sales_data(file_path):

    df = pd.read_csv(
        file_path,
        low_memory=False
    )

    return df


# Calculate Business KPIs
def calculate_kpis(df):

    total_revenue = df["Revenue"].sum()

    total_units = df["Quantity"].sum()

    total_invoices = df["InvoiceNo"].nunique()

    unique_products = df["Description"].nunique()

    total_countries = df["Country"].nunique()

    return {
        "Total Revenue": total_revenue,
        "Total Units Sold": total_units,
        "Total Invoices": total_invoices,
        "Unique Products": unique_products,
        "Countries": total_countries
    }


# Monthly Revenue Analysis
def monthly_revenue(df):

    data = df.copy()

    data["InvoiceDate"] = pd.to_datetime(
        data["InvoiceDate"],
        errors="coerce"
    )

    data = data.dropna(subset=["InvoiceDate"])

    data["Month"] = (
        data["InvoiceDate"].dt.to_period("M").astype(str)
    )

    monthly_data = (
        data.groupby("Month")["Revenue"]
        .sum()
        .reset_index()
    )

    return monthly_data


# Top Products Analysis
def top_products(df, limit=10):

    products = (
        df.groupby("Description")["Revenue"]
        .sum()
        .reset_index()
        .sort_values(
            by="Revenue",
            ascending=False
        )
        .head(limit)
    )

    return products


# Country-wise Revenue Analysis
def country_revenue(df):

    countries = (
        df.groupby("Country")["Revenue"]
        .sum()
        .reset_index()
        .sort_values(
            by="Revenue",
            ascending=False
        )
    )

    return countries
