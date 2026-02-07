import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")
# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Create Total Sales column
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Total revenue
total_revenue = df["Total_Sales"].sum()
print("Total Revenue:", total_revenue)

# Top-selling product
top_product = df.groupby("Product")["Total_Sales"].sum().idxmax()
print("Top Selling Product:", top_product)

# Sales by category
category_sales = df.groupby("Category")["Total_Sales"].sum()
print("\nSales by Category:")
print(category_sales)

# Monthly sales trend
df["Month"] = df["Date"].dt.month
monthly_sales = df.groupby("Month")["Total_Sales"].sum()
print("\nMonthly Sales Trend:")
print(monthly_sales)
