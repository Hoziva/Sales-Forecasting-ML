
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Retail Sales Forecasting",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #1B2333;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #30394A;
}
h1, h2, h3 {
    color: #FFFFFF;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    file_path = Path("dataset") / "Online Retail.xlsx"

    df = pd.read_excel(file_path)

    # Same cleaning as the notebook
    df = df.drop_duplicates()
    df = df.dropna(subset=["Description", "CustomerID"])

    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ].copy()

    # Calculate revenue
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # Extract date
    df["Date"] = pd.to_datetime(
        df["InvoiceDate"]
    ).dt.normalize()

    return df


try:
    df = load_data()
except Exception as e:
    st.error(f"Could not load dataset: {e}")
    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 Retail Analytics")
st.sidebar.caption("Sales Forecasting System")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

countries = sorted(df["Country"].dropna().unique())

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    countries,
    default=countries
)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# ---------------- FILTER DATA ----------------
filtered_df = df[
    df["Country"].isin(selected_countries)
].copy()

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["Date"] >= pd.Timestamp(start_date)) &
        (filtered_df["Date"] <= pd.Timestamp(end_date))
    ]

# ---------------- HEADER ----------------
st.title("Retail Sales Forecasting Dashboard")

st.markdown(
    "Interactive analysis of historical retail sales performance."
)

st.divider()

if filtered_df.empty:
    st.warning("No sales records found for the selected filters.")
    st.stop()

# ---------------- KPI CALCULATIONS ----------------
total_revenue = filtered_df["Revenue"].sum()
total_orders = filtered_df["InvoiceNo"].nunique()
total_quantity = filtered_df["Quantity"].sum()
total_customers = filtered_df["CustomerID"].nunique()

# ---------------- KPI CARDS ----------------
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

c2.metric(
    "Total Transactions",
    f"{total_orders:,}"
)

c3.metric(
    "Units Sold",
    f"{total_quantity:,}"
)

c4.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

st.divider()

# ---------------- DAILY SALES ----------------
daily_sales = filtered_df.groupby("Date").agg(
    Total_Revenue=("Revenue", "sum")
).reset_index()

# ---------------- MONTHLY SALES ----------------
monthly_sales = filtered_df.copy()

monthly_sales["Month"] = (
    monthly_sales["Date"].dt.to_period("M").astype(str)
)

monthly_sales = monthly_sales.groupby("Month").agg(
    Revenue=("Revenue", "sum")
).reset_index()

# ---------------- CHART 1 ----------------
st.subheader("Daily Revenue Trend")

fig_daily = px.line(
    daily_sales,
    x="Date",
    y="Total_Revenue",
    markers=True,
    template="plotly_dark",
    title="Daily Retail Revenue"
)

fig_daily.update_layout(
    xaxis_title="Date",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(
    fig_daily,
    use_container_width=True
)

# ---------------- CHART 2 ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Revenue")

    fig_monthly = px.bar(
        monthly_sales,
        x="Month",
        y="Revenue",
        template="plotly_dark",
        title="Monthly Sales Performance"
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

with col2:
    st.subheader("Revenue by Country")

    country_sales = filtered_df.groupby(
        "Country"
    )["Revenue"].sum().reset_index()

    country_sales = country_sales.sort_values(
        "Revenue", ascending=False
    ).head(10)

    fig_country = px.bar(
        country_sales,
        x="Revenue",
        y="Country",
        orientation="h",
        template="plotly_dark",
        title="Top 10 Countries"
    )

    fig_country.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_country,
        use_container_width=True
    )

# ---------------- DATA TABLE ----------------
st.divider()

st.subheader("Sales Data Preview")

st.dataframe(
    filtered_df[
        [
            "InvoiceNo",
            "InvoiceDate",
            "Description",
            "Quantity",
            "UnitPrice",
            "Revenue",
            "Country"
        ]
    ].head(100),
    use_container_width=True
)

# ---------------- DOWNLOAD ----------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Sales Data",
    data=csv,
    file_name="retail_sales_data.csv",
    mime="text/csv"
)

st.caption("Retail Sales Forecasting System | Built with Python and Streamlit")
