# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load Dataset
try:
    df = pd.read_csv("sales_data.csv")
except FileNotFoundError:
    print("Error: sales_data.csv file not found")
    exit()

# Step 2: Display first rows
print("Sample Data:")
print(df.head())

# Step 3: Data Cleaning
df = df.dropna()

# Convert date column safely
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

# Drop rows where date conversion failed
df = df.dropna(subset=['Order Date'])

# Step 4: Create KPIs
total_sales = df['Sales'].sum()
total_orders = df.shape[0]
average_sales = df['Sales'].mean()

print("\n--- KPI Metrics ---")
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Average Sales:", average_sales)

# Step 5: Sales by Category
category_sales = df.groupby('Category')['Sales'].sum()
print("\nSales by Category:")
print(category_sales)

# Step 6: Top 5 Products
top_products = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print("\nTop 5 Products:")
print(top_products)

# Step 7: Sales by Region
region_sales = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:")
print(region_sales)

# Step 8: Monthly Sales Trend
df['Month'] = df['Order Date'].dt.month
monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Step 9: Visualization

# Monthly Trend
plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Category Sales
plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# Region Sales
plt.figure()
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

# Step 10: Save Results
monthly_sales.to_csv("monthly_sales.csv")
category_sales.to_csv("category_sales.csv")
region_sales.to_csv("region_sales.csv")

print("\nAnalysis Completed Successfully!")