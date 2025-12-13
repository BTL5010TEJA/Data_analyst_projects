
import pandas as pd

df = pd.read_csv('../data/raw/sales_raw.csv')
df['Date'] = pd.to_datetime(df['Date'])

df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month_name()
df['Profit'] = df['Sales'] - df['Cost']
df['Profit_Margin'] = round((df['Profit'] / df['Sales']) * 100, 2)

df.dropna(inplace=True)

df.to_csv('../data/processed/sales_cleaned.csv', index=False)

print("Cleaned dataset saved successfully")
