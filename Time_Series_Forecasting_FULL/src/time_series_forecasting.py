
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error

# Load dataset
df = pd.read_csv('../data/raw/monthly_sales.csv', parse_dates=['Date'])
df.set_index('Date', inplace=True)

# Train-test split
train = df.iloc[:-12]
test = df.iloc[-12:]

# ARIMA model
model = ARIMA(train['Sales'], order=(1,1,1))
model_fit = model.fit()

# Forecast
forecast = model_fit.forecast(steps=12)

# Evaluation
mae = mean_absolute_error(test['Sales'], forecast)
print("Mean Absolute Error:", round(mae, 2))

# Save forecast
forecast_df = pd.DataFrame({
    'Date': test.index,
    'Forecasted_Sales': forecast.values
})
forecast_df.to_csv('../data/processed/sales_forecast.csv', index=False)

print(forecast_df.head())
