# ==========================================
# CODSOFT DATA ANALYTICS INTERNSHIP
# Task 2: Exploratory Data Analysis (EDA)
# Dataset: Superstore.csv
# ==========================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("Superstore.csv", encoding='latin1')

# ------------------------------------------
# Basic Information
# ------------------------------------------

print("First 5 Rows")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nDataset Information")
print(df.info())

print("\nSummary Statistics")
print(df.describe())

# ------------------------------------------
# Missing Values
# ------------------------------------------

print("\nMissing Values")
print(df.isnull().sum())

# ------------------------------------------
# Duplicate Records
# ------------------------------------------

print("\nDuplicate Rows:", df.duplicated().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# ------------------------------------------
# Data Types
# ------------------------------------------

print("\nData Types")
print(df.dtypes)

# ------------------------------------------
# Convert Order Date
# ------------------------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"])

# ------------------------------------------
# Sales by Category
# ------------------------------------------

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Profit by Category
# ------------------------------------------

category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
category_profit.plot(kind="bar")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Sales by Region
# ------------------------------------------

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Customer Segment
# ------------------------------------------

segment_sales = df.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(7,7))
segment_sales.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Sales by Customer Segment")
plt.show()

# ------------------------------------------
# Monthly Sales Trend
# ------------------------------------------

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12,5))
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Sales Distribution
# ------------------------------------------

plt.figure(figsize=(8,5))
plt.hist(df["Sales"], bins=30)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Profit Distribution
# ------------------------------------------

plt.figure(figsize=(8,5))
plt.hist(df["Profit"], bins=30)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Box Plot
# ------------------------------------------

plt.figure(figsize=(8,5))
plt.boxplot(df["Sales"])
plt.title("Box Plot of Sales")
plt.show()

# ------------------------------------------
# Scatter Plot
# ------------------------------------------

plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Correlation Heatmap
# ------------------------------------------

numeric_df = df.select_dtypes(include=np.number)

corr = numeric_df.corr()

plt.figure(figsize=(8,6))
plt.imshow(corr, cmap="coolwarm", interpolation="nearest")
plt.colorbar()

plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Top 10 Products by Sales
# ------------------------------------------

top_products = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))
top_products.plot(kind="bar")
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("graph_name.png")
plt.close()

# ------------------------------------------
# Business Insights
# ------------------------------------------

print("\n===== BUSINESS INSIGHTS =====")
print("1. Category-wise sales and profit calculated.")
print("2. Regional sales performance analyzed.")
print("3. Customer segment contribution identified.")
print("4. Monthly sales trend observed.")
print("5. Sales and Profit relationship visualized.")
print("6. Correlation between numerical variables analyzed.")
print("7. Top-performing sub-categories identified.")

# ------------------------------------------
# Save Cleaned Dataset
# ------------------------------------------

df.to_csv("Superstore_Cleaned.csv", index=False)

print("\nEDA Completed Successfully!")