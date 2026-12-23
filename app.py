from pathlib import Path

import pandas as pd
import streamlit as st


# Find the project folders relative to this app.py file
PROJECT = Path(__file__).resolve().parents[1]
DATA = PROJECT / "data" / "processed"

st.set_page_config(
    page_title="EduPro Forecast Dashboard",
    layout="wide"
)

st.title("EduPro Course Demand and Revenue")
st.caption("Historical summaries and pilot forecasts from 2025 data.")

# Load the prepared CSV files
monthly = pd.read_csv(DATA / "course_month_summary.csv")
demand = pd.read_csv(DATA / "demand_forecast_results.csv")
revenue = pd.read_csv(DATA / "revenue_forecast_results.csv")
categories = pd.read_csv(DATA / "category_revenue_summary.csv")

# Make sure forecast and summary values are numeric
for dataframe, columns in [
    (monthly, ["TransactionCount", "CourseRevenue"]),
    (demand, ["TransactionCount", "PredictedTransactions"]),
    (revenue, ["CourseRevenue", "BaselineRevenue", "PredictedRevenue"]),
    (categories, ["TotalRevenue"]),
]:
    for column in columns:
        if column in dataframe.columns:
            dataframe[column] = pd.to_numeric(
                dataframe[column],
                errors="coerce"
            ).fillna(0)

# Summary numbers
total_transactions = int(monthly["TransactionCount"].sum())
total_revenue = monthly["CourseRevenue"].sum()
number_of_courses = monthly["CourseID"].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Transactions in dataset", f"{total_transactions:,}")
col2.metric("Revenue in dataset", f"${total_revenue:,.2f}")
col3.metric("Courses", number_of_courses)

# Category and course filters
st.header("Monthly transactions and revenue")

category_options = ["All categories"] + sorted(
    monthly["CourseCategory"].dropna().unique().tolist()
)
selected_category = st.selectbox(
    "Choose a course category",
    category_options
)

if selected_category == "All categories":
    filtered_monthly = monthly.copy()
else:
    filtered_monthly = monthly[
        monthly["CourseCategory"] == selected_category
    ].copy()

course_options = ["All courses"] + sorted(
    filtered_monthly["CourseName"].dropna().unique().tolist()
)
selected_course = st.selectbox(
    "Choose a course",
    course_options
)

if selected_course != "All courses":
    filtered_monthly = filtered_monthly[
        filtered_monthly["CourseName"] == selected_course
    ]

totals = (
    filtered_monthly.groupby("Month", as_index=False)
    .agg(
        Transactions=("TransactionCount", "sum"),
        Revenue=("CourseRevenue", "sum")
    )
    .sort_values("Month")
)

st.subheader("Monthly revenue")
st.line_chart(totals.set_index("Month")[["Revenue"]])

st.subheader("Monthly transactions")
st.line_chart(totals.set_index("Month")[["Transactions"]])

# Category revenue chart
st.header("Revenue by category")
category_chart = (
    categories.sort_values("TotalRevenue", ascending=True)
    .set_index("CourseCategory")[["TotalRevenue"]]
)
st.bar_chart(category_chart)

# Demand forecast comparison
st.header("Demand forecast check: October–December 2025")

demand_monthly = (
    demand.groupby("Month", as_index=False)
    .agg(
        ActualTransactions=("TransactionCount", "sum"),
        PredictedTransactions=("PredictedTransactions", "sum")
    )
    .sort_values("Month")
)

st.line_chart(demand_monthly.set_index("Month"))

# Revenue forecast comparison
st.header("Revenue forecast check: October–December 2025")

revenue_monthly = (
    revenue.groupby("Month", as_index=False)
    .agg(
        ActualRevenue=("CourseRevenue", "sum"),
        BaselineRevenue=("BaselineRevenue", "sum"),
        PredictedRevenue=("PredictedRevenue", "sum")
    )
    .sort_values("Month")
)

st.line_chart(revenue_monthly.set_index("Month"))

st.caption(
    "Forecasts are estimates. The evaluation uses only October–December 2025, "
    "so treat the results as a pilot."
)