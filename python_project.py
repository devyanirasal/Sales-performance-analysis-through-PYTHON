
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

print("Libraries imported successfully!")


# Load dataset
df = pd.read_csv('C:/Users/Dell/Downloads/Sales performance analysis - sales_data_sample.csv')

print(df.head())

# Display first five records
print(df.head())

# Dataset information
print(df.info())

# Number of rows and columns
print(df.shape)

# Statistical summary
print(df.describe())

# Column names
print(df.columns)


# Check missing values
print(df.isnull().sum())

# Check duplicate records
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Convert date column
df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'])

print("Data cleaning completed!")


# Total Revenue
total_revenue = df['SALES'].sum()

# Total Orders
total_orders = df['ORDERNUMBER'].nunique()

# Total Units Sold
total_units = df['QUANTITYORDERED'].sum()

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Units Sold:", total_units)


# Region-wise sales analysis
region_sales = df.groupby('COUNTRY')['SALES'].sum()

print(region_sales)

region_sales.plot(
    kind='bar',
    figsize=(8,5),
    title='Country-wise Sales Performance',
    color='skyblue'
)

plt.xlabel("Country")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Category-wise sales analysis
category_sales = df.groupby('PRODUCTLINE')['SALES'].sum()

plt.figure(figsize=(8,5))

category_sales.plot(
    kind='bar',
    color=['skyblue', 'orange', 'lightgreen']
)

plt.title("Product Line-wise Sales")
plt.xlabel("Product Line")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# Monthly sales analysis
df['Month'] = df['ORDERDATE'].dt.month_name()

monthly_sales = df.groupby('Month')['SALES'].sum()

month_order = [
    'January', 'February', 'March',
    'April', 'May', 'June',
    'July', 'August', 'September',
    'October', 'November', 'December'
]

monthly_sales = monthly_sales.reindex(month_order)

plt.figure(figsize=(9,5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker='o',
    linewidth=2
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()


# Deal size analysis
salesperson = df.groupby('DEALSIZE')['SALES'].sum()

salesperson = salesperson.sort_values(ascending=False)

print(salesperson)

salesperson.plot(
    kind='bar',
    figsize=(9,5),
    color='purple'
)

plt.title("Deal Size-wise Sales")
plt.xlabel("Deal Size")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# Quantity vs Sales analysis
plt.figure(figsize=(8,5))

plt.scatter(
    df['QUANTITYORDERED'],
    df['SALES'],
    color='green'
)

plt.title("Quantity Ordered vs Sales Analysis")
plt.xlabel("Quantity Ordered")
plt.ylabel("Revenue")

plt.tight_layout()
plt.show()


print("\nSales Performance Analysis Completed Successfully!")
