
import pandas as pd

df = pd.read_csv('../data/processed/sales_cleaned.csv')

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_sales) * 100

region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
category_sales = df.groupby('Category')['Sales'].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Profit Margin %:", round(profit_margin,2))
print("\nSales by Region:\n", region_sales)
print("\nSales by Category:\n", category_sales)
