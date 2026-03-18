# Sales Data Analysis

## Project Overview
This project analyses a multi-year retail sales dataset to identify patterns, trends, and useful business insights across products, categories, time, and regions.

## Objectives
- Explore the dataset structure, data types, and missing values.
- Clean and prepare the data for analysis (dates, numeric columns, derived metrics).
- Analyse sales and profit trends over time (by Year-Month).
- Identify top-performing categories, sub-categories, and regions (states and cities).
- Classify transaction performance (high / medium / loss) based on profit.
- Present findings clearly using tables, printed summaries, and visualisations.

## Dataset
- **File:** `data/sales_data.csv`  
- **Main fields:**  
  - Order ID, Amount, Profit, Quantity  
  - Category, Sub-Category  
  - PaymentMode  
  - Order Date, Year-Month  
  - CustomerName, State, City  

The dataset contains transactional sales records over several years for multiple product categories and US regions. [file:1]

## Tools Used
- Python
- Pandas
- Matplotlib

## Analysis Performed
- Data loading and initial inspection (`head`, data types, summary statistics).
- Data cleaning:
  - Converting `Order Date` to datetime.
  - Ensuring `Amount`, `Profit`, and `Quantity` are numeric.
  - Dropping rows with missing key values.
  - Creating a `Profit_Margin` metric.
- Trend analysis:
  - Total sales and profit by `Year-Month`.
  - Line charts of sales and profit over time.
- Performance analysis:
  - Total sales and profit by `Category`.
  - Top 10 `Sub-Category` groups by sales.
  - Top 10 States and Cities by sales.
- Performance classification:
  - Labelling each row as **high**, **medium**, or **loss** based on profit.

## Project Structure
- `README.md` – project description and documentation  
- `sales_analysis.py` – main Python analysis script  
- `data/sales_data.csv` – sales dataset used in the project  

