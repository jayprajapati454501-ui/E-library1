import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="E-Library Data Insights",
    page_icon="📚",
    layout="wide"
)

# Load CSV Data
FILE_NAME = "elibrary_data.csv"

try:
    df = pd.read_csv(FILE_NAME)
except FileNotFoundError:
    st.error(f"{FILE_NAME} not found. Please place the CSV file in the same folder.")
    st.stop()
df["Issue_Date"] = pd.to_datetime(df["Issue_Date"], errors="coerce")
df["Return_Date"] = pd.to_datetime(df["Return_Date"], errors="coerce")



st.title("📚 E-Library Data Insights Dashboard")
st.markdown("Analyze library transactions, books, members, categories and fines.")


st.sidebar.header("🔎 Filters")

categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

statuses = ["All"] + sorted(df["Status"].dropna().unique().tolist())

selected_status = st.sidebar.selectbox(
    "Select Status",
    statuses
)




filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_status != "All":
    filtered_df = filtered_df[
        filtered_df["Status"] == selected_status
    ]


total_transactions = len(filtered_df)

total_books = filtered_df["Book_ID"].nunique()

total_members = filtered_df["Member_ID"].nunique()

issued_books = len(
    filtered_df[filtered_df["Status"] == "Issued"]
)

returned_books = len(
    filtered_df[filtered_df["Status"] == "Returned"]
)

total_fine = filtered_df["Fine"].sum()


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "📖 Transactions",
    total_transactions
)

col2.metric(
    "📚 Books",
    total_books
)

col3.metric(
    "👥 Members",
    total_members
)

col4.metric(
    "📕 Issued",
    issued_books
)

col5.metric(
    "💰 Total Fine",
    f"₹{total_fine}"
)

st.divider()

col1, col2 = st.columns(2)

with col1:

    category_data = (
        filtered_df
        .groupby("Category")
        .size()
        .reset_index(name="Transactions")
    )

    fig_category = px.bar(
        category_data,
        x="Category",
        y="Transactions",
        title="Transactions by Category",
        text="Transactions"
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

with col2:

    status_data = (
        filtered_df
        .groupby("Status")
        .size()
        .reset_index(name="Count")
    )

    fig_status = px.pie(
        status_data,
        names="Status",
        values="Count",
        title="Book Issue Status",
        hole=0.4
    )

    st.plotly_chart(
        fig_status,
        use_container_width=True
    )



col1, col2 = st.columns(2)

with col1:

    book_data = (
        filtered_df
        .groupby("Book_Title")
        .size()
        .reset_index(name="Issues")
        .sort_values("Issues", ascending=False)
        .head(10)
    )

    fig_books = px.bar(
        book_data,
        x="Issues",
        y="Book_Title",
        orientation="h",
        title="Top 10 Most Borrowed Books",
        text="Issues"
    )

    st.plotly_chart(
        fig_books,
        use_container_width=True
    )

with col2:

    fine_data = (
        filtered_df
        .groupby("Category")["Fine"]
        .sum()
        .reset_index()
    )

    fig_fine = px.bar(
        fine_data,
        x="Category",
        y="Fine",
        title="Fine Collection by Category",
        text="Fine"
    )

    st.plotly_chart(
        fig_fine,
        use_container_width=True
    )

st.subheader("📅 Transaction Trend")

filtered_df["Month"] = (
    filtered_df["Issue_Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_data = (
    filtered_df
    .groupby("Month")
    .size()
    .reset_index(name="Transactions")
)

fig_monthly = px.line(
    monthly_data,
    x="Month",
    y="Transactions",
    markers=True,
    title="Monthly Library Transactions"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)


st.subheader("👥 Member Activity")

member_data = (
    filtered_df
    .groupby("Member_Name")
    .agg(
        Transactions=("Transaction_ID", "count"),
        Total_Fine=("Fine", "sum")
    )
    .reset_index()
    .sort_values("Transactions", ascending=False)
)

st.dataframe(
    member_data,
    use_container_width=True
)


st.subheader("📋 Library Transaction Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Download Filtered Data
csv_data = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇️ Download Filtered CSV",
    data=csv_data,
    file_name="filtered_elibrary_data.csv",
    mime="text/csv"
)

# Footer
st.divider()

st.caption(
    "E-Library Data Insights Dashboard | Python + Pandas + Streamlit + Plotly"
)