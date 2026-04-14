import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


# PAGE CONFIG

st.set_page_config(page_title="AI Business Dashboard", layout="wide")

st.title("📊 AI-Powered Business Decision Intelligence Dashboard")


# LOAD DATA

@st.cache_data
def load_data():
    df = pd.read_excel("Online Retail.xlsx")
    return df

df = load_data()

# DATA CLEANING

df = df.dropna()
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
df['Revenue'] = df['Quantity'] * df['UnitPrice']
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Month'] = df['InvoiceDate'].dt.to_period('M')


# SIDEBAR FILTER

st.sidebar.header("🔍 Filters")

countries = df['Country'].unique()
selected_country = st.sidebar.selectbox("Select Country", ["All"] + list(countries))

if selected_country != "All":
    df = df[df['Country'] == selected_country]


# KPI CALCULATIONS

total_revenue = df['Revenue'].sum()
total_orders = df['InvoiceNo'].nunique()
top_country = df.groupby('Country')['Revenue'].sum().idxmax()

# MONTHLY SALES

monthly_sales = df.groupby('Month')['Revenue'].sum()
monthly_sales.index = monthly_sales.index.astype(str)


# ML: SALES PREDICTION

def predict_sales(monthly_sales):
    X = np.arange(len(monthly_sales)).reshape(-1, 1)
    y = monthly_sales.values

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[len(monthly_sales)]])
    prediction = model.predict(future)

    return prediction[0]

prediction = predict_sales(monthly_sales)


# AI RECOMMENDATIONS

def generate_smart_recommendations(df):
    insights = []

    revenue = df['Revenue'].sum()
    uk_sales = df[df['Country'] == 'United Kingdom']['Revenue'].sum()

    if uk_sales / revenue > 0.7:
        insights.append("⚠️ High dependency on UK market. Expand to other regions.")

    monthly = df.groupby('Month')['Revenue'].sum()

    if monthly.iloc[-1] < monthly.mean():
        insights.append("📉 Recent sales below average. Increase marketing efforts.")

    top_products = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(3)

    insights.append(f"🔥 Focus on top products: {list(top_products.index)}")

    if len(insights) == 0:
        insights.append("✅ Business is performing well. Maintain strategy.")

    return insights

recommendations = generate_smart_recommendations(df)


# TABS UI

tab1, tab2, tab3 = st.tabs(["📊 Overview", "🧠 Insights", "🔮 Prediction"])


# TAB 1: OVERVIEW

with tab1:
    st.subheader("📊 Key Metrics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"{total_revenue:.2f}")
    col2.metric("Total Orders", total_orders)
    col3.metric("Top Country", top_country)

    st.subheader("📈 Monthly Sales Trend")

    fig, ax = plt.subplots()
    ax.plot(monthly_sales.index, monthly_sales.values, marker='o')
    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.subheader("🌍 Top Countries")
    country_sales = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(5)
    st.bar_chart(country_sales)


# TAB 2: INSIGHTS

with tab2:
    st.subheader("🧠 AI Business Recommendations")

    for rec in recommendations:
        st.write(rec)

    st.subheader("🏆 Top Products")
    top_products = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(5)
    st.bar_chart(top_products)


# TAB 3: PREDICTION

with tab3:
    st.subheader("🔮 Future Sales Prediction")

    st.metric("Next Month Predicted Revenue", f"{prediction:.2f}")

    # Plot with prediction
    fig2, ax2 = plt.subplots()
    ax2.plot(monthly_sales.index, monthly_sales.values, marker='o', label="Actual")

    future_month = "Next"
    extended_index = list(monthly_sales.index) + [future_month]
    extended_values = list(monthly_sales.values) + [prediction]

    ax2.plot(extended_index, extended_values, linestyle='--', marker='o', label="Prediction")

    plt.xticks(rotation=45)
    plt.legend()

    st.pyplot(fig2)


# DATA PREVIEW + DOWNLOAD

st.subheader("📄 Data Preview")
st.dataframe(df.head())

st.download_button("⬇️ Download Data", df.to_csv(index=False), "filtered_data.csv")




