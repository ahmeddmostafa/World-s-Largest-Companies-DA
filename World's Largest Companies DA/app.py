import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="World's Largest Companies Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊  World's Largest Companies Dashboard")

st.markdown(
    "Analyze revenue, profit, employees, and profitability of the world's largest companies."
)

df = pd.read_csv("D:\Instant\DA Project\cleaned_data\cleaned\cleaned.csv")

st.sidebar.header("Filters")

selected_countries = st.sidebar.multiselect(
    "Select Country",
    options=sorted(df["country"].unique()),
    default=sorted(df["country"].unique())
)

selected_industries = st.sidebar.multiselect(
    "Select Industry",
    options=sorted(df["industry"].unique()),
    default=sorted(df["industry"].unique())
)

selected_profitability = st.sidebar.multiselect(
    "Profitability Category",
    options=sorted(df["profitability_category"].unique()),
    default=sorted(df["profitability_category"].unique())
)

filtered_df = df[
    (df["country"].isin(selected_countries))
    & (df["industry"].isin(selected_industries))
    & (
        df["profitability_category"].isin(
            selected_profitability
        )
    )
]

total_companies = filtered_df.shape[0]
total_revenue = filtered_df["revenue"].sum()
total_profit = filtered_df["profit"].sum()
total_employees = filtered_df["employees"].sum()
avg_profit_margin = filtered_df["profit_margin"].mean()
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Companies",
    f"{total_companies:,}"
)

col2.metric(
    "Revenue",
    f"${total_revenue:,.0f} M"
)

col3.metric(
    "Profit",
    f"${total_profit:,.0f} M"
)

col4.metric(
    "Employees",
    f"{total_employees:,}"
)

col5.metric(
    "Avg Profit Margin",
    f"{avg_profit_margin:.2f}%"
)

st.markdown("---")

st.subheader("🏆 Top 10 Companies by Revenue")

top_10 = filtered_df.sort_values(
    by="revenue",
    ascending=False
).head(10)

fig1 = px.bar(
    top_10,
    x="company",
    y="revenue",
    color="industry",
    title="Top 10 Companies by Revenue"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.subheader("📈 Revenue vs Profit")

fig2 = px.scatter(
    filtered_df,
    x="revenue",
    y="profit",
    color="industry",
    size="employees",
    hover_name="company",
    title="Revenue vs Profit"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.subheader("🌍 Top Countries by Number of Companies")

country_counts = (
    filtered_df["country"]
    .value_counts()
    .head(10)
)

fig3 = px.bar(
    x=country_counts.index,
    y=country_counts.values,
    labels={
        "x": "Country",
        "y": "Number of Companies"
    }
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.subheader("💰 Profitability Categories")

fig4 = px.pie(
    filtered_df,
    names="profitability_category",
    title="Profitability Categories"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.subheader("📋 Company Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)