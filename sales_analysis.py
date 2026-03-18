# I used the necessary libraries for data analysis and visualization
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# So i loaded my data & explorated the data 


data_path = Path(__file__).resolve().parent / "data" / "sales_data.csv"
df = pd.read_csv(data_path)

print("First 5 rows:")
print(df.head())

print("\nColumns and data types:")
print(df.dtypes)

print("\nMissing values per column:")
print(df.isna().sum())

print("\nBasic statistics for numeric columns:")
print(df.describe())



# Here i did data cleaning & preparation


# I the Converted date
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# Ensure we have a Year-Month column for monthly trend analysis
if "Year-Month" not in df.columns:
    df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)

# Ensured numeric columns
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

# i droped rows with missing key values
df = df.dropna(subset=["Amount", "Profit", "Quantity", "Category", "Sub-Category", "Order Date"])

print("\nShape after cleaning:", df.shape)

# I created a calculated metric
df["Profit_Margin"] = df["Profit"] / df["Amount"]



# Sales trends over time


# Use existing Year-Month column for monthly trends
sales_by_month = df.groupby("Year-Month")["Amount"].sum().sort_index()
profit_by_month = df.groupby("Year-Month")["Profit"].sum().sort_index()

print("\nTotal sales by Year-Month:")
print(sales_by_month.tail())

print("\nTotal profit by Year-Month:")
print(profit_by_month.tail())

# Line plot: sales over time
plt.figure(figsize=(10, 5))
sales_by_month.plot(kind="line")
plt.title("Total Sales by Year-Month")
plt.xlabel("Year-Month")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Line plot: profit over time
plt.figure(figsize=(10, 5))
profit_by_month.plot(kind="line", color="green")
plt.title("Total Profit by Year-Month")
plt.xlabel("Year-Month")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 4. They are top-performing categories/products

# Category level
category_sales = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

print("\nTotal sales by Category:")
print(category_sales)

print("\nTotal profit by Category:")
print(category_profit)

plt.figure(figsize=(6, 4))
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()

# Sub-category level (top 10)
subcat_sales = df.groupby("Sub-Category")["Amount"].sum().sort_values(ascending=False)
subcat_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)

print("\nTop 10 Sub-Categories by Sales:")
print(subcat_sales.head(10))

plt.figure(figsize=(8, 4))
subcat_sales.head(10).plot(kind="bar")
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()



# shows the  Regional performance


state_sales = df.groupby("State")["Amount"].sum().sort_values(ascending=False).head(10)
city_sales = df.groupby("City")["Amount"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 States by Sales:")
print(state_sales)

print("\nTop 10 Cities by Sales:")
print(city_sales)

plt.figure(figsize=(8, 4))
state_sales.plot(kind="bar")
plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 4))
city_sales.plot(kind="bar")
plt.title("Top 10 Cities by Sales")
plt.xlabel("City")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()


#  Simple performance “classification”


def classify_performance(p):
    if p > 1000:
        return "high"
    elif p < 0:
        return "loss"
    else:
        return "medium"

df["performance_label"] = df["Profit"].apply(classify_performance)

print("\nPerformance label counts:")
print(df["performance_label"].value_counts())


# -----------------------------
# 7. Text summary for quick insights


print("\n--- Quick summary hints ---")
print("Best sales Category:", category_sales.idxmax())
print("Best profit Category:", category_profit.idxmax())
print("Best State by sales:", state_sales.idxmax())
print("Best City by sales:", city_sales.idxmax())
