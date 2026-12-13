import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Dashboard title
st.title("📊 Sales Performance Dashboard")
st.write("Interactive Sales Data Analysis")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

categories = st.sidebar.multiselect(
    "Select Category",
    df['Category'].unique(),
    default=df['Category'].unique()
)

regions = st.sidebar.multiselect(
    "Select Region",
    df['Region'].unique(),
    default=df['Region'].unique()
)

# Filter dataset
filtered_df = df[
    (df['Category'].isin(categories)) &
    (df['Region'].isin(regions))
]

# KPI calculations
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df['Order ID'].nunique()
total_customers = filtered_df['Customer ID'].nunique()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Customers", f"{total_customers:,}")

st.divider()

# Sales by Category
st.subheader("Sales by Category")

category_sales = filtered_df.groupby(
    'Category', as_index=False
)['Sales'].sum()

fig1 = px.bar(
    category_sales,
    x='Category',
    y='Sales',
    color='Category',
    title="Category-wise Sales"
)

st.plotly_chart(fig1, use_container_width=True)

# Sales by Region
st.subheader("Sales by Region")

region_sales = filtered_df.groupby(
    'Region', as_index=False
)['Sales'].sum()

fig2 = px.pie(
    region_sales,
    names='Region',
    values='Sales',
    title="Regional Sales Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly Sales Trend
st.subheader("Monthly Sales Trend")

monthly_sales = filtered_df.groupby(
    filtered_df['Order Date'].dt.to_period('M')
)['Sales'].sum().reset_index()

monthly_sales['Order Date'] = (
    monthly_sales['Order Date'].astype(str)
)

fig3 = px.line(
    monthly_sales,
    x='Order Date',
    y='Sales',
    markers=True,
    title="Monthly Sales Performance"
)

st.plotly_chart(fig3, use_container_width=True)

# Top Products
st.subheader("Top 10 Products")

top_products = filtered_df.groupby(
    'Product Name', as_index=False
)['Sales'].sum().sort_values(
    by='Sales', ascending=False
).head(10)

fig4 = px.bar(
    top_products,
    x='Sales',
    y='Product Name',
    orientation='h',
    title="Top 10 Products by Sales"
)

st.plotly_chart(fig4, use_container_width=True)

# Display dataset
st.subheader("Sales Data Table")

st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard generated successfully!")