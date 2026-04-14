import pandas as pd

# Load Dataset
df = pd.read_excel("Online Retail.xlsx")
print("Before Cleaning:", df.shape)

# Data Cleaning
# Remove missing values
df = df.dropna()

# Remove cancelled/invalid orders (negative or zero quantity)
df = df[df['Quantity'] > 0]

# Remove invalid prices
df = df[df['UnitPrice'] > 0]
print("After Cleaning:", df.shape)

# Preview Clean Data
print(df.head())

# Create Revenue Column
df['Revenue'] = df['Quantity'] * df['UnitPrice']
print("Total Revenue:", df['Revenue'].sum())

#Top Countries by Revenue
top_countries = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False)
print("\nTop Countries:\n", top_countries.head())

#Top Products
top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False)
print("\nTop Products:\n", top_products.head())

#Monthly Sales Trend
# Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Extract Month-Year
df['Month'] = df['InvoiceDate'].dt.to_period('M')

# Group by Month
monthly_sales = df.groupby('Month')['Revenue'].sum()

print("\nMonthly Sales Trend:\n", monthly_sales.head(10))
import matplotlib.pyplot as plt
monthly_sales.plot(kind='line', figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#Decision Engine (Advanced)

print("\n--- Business Recommendations ---")

# Revenue Analysis
total_revenue = df['Revenue'].sum()

if total_revenue < 5000000:
    print("👉 Revenue is low. Increase marketing efforts.")
else:
    print("👉 Revenue is strong. Focus on scaling operations.")

# Country Dependency
top_country = df.groupby('Country')['Revenue'].sum().idxmax()
print(f"👉 Highest revenue comes from: {top_country}")

if top_country == "United Kingdom":
    print("👉 Business is highly dependent on UK. Expand to other countries.")

# Product Demand
top_product = df.groupby('Description')['Quantity'].sum().idxmax()
print(f"👉 Top selling product: {top_product}")
print("👉 Increase stock for high-demand products.")

# Monthly Trends Insight
best_month = monthly_sales.idxmax()
worst_month = monthly_sales.idxmin()

print(f"👉 Best sales month: {best_month}")
print(f"👉 Lowest sales month: {worst_month}")
print("👉 Plan marketing strategies for low-performing months.")
