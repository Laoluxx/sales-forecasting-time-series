import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np



# Load the data
df = pd.read_csv(r"C:\Users\user\Downloads\project_folder\Time_series_analysis\Data\Superstore_data.csv", encoding="latin1")

# Use print() to see the results in the terminal
print("--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- COLUMN NAMES ---")
print(df.columns)

print("\n--- DATASET SUMMARY ---")
print(df.info())

##
df['Order Date'] = pd.to_datetime(df['Order Date'])
df.info()

df_ts = df[['Order Date', 'Sales']].copy()
df_ts.head()

df_ts.isnull().sum()

monthly_sales = df_ts.groupby(pd.Grouper(key='Order Date', freq='ME'))['Sales'].sum().reset_index()
print("--- Monthly Sales Totals ---")
print(monthly_sales.head())

monthly_sales.set_index('Order Date', inplace=True)
monthly_sales.head()

monthly_sales = monthly_sales.sort_index()
print(monthly_sales.index.min())
print(monthly_sales.index.max())
print(monthly_sales.shape)

monthly_sales.head()
monthly_sales.tail()

##
import os
os.makedirs("charts", exist_ok=True)

plt.figure(figsize=(12,6))
plt.plot(monthly_sales.index, monthly_sales['Sales'], marker='o')
plt.title('Monthly Sales Trend', fontsize=14)
plt.xlabel('Date')
plt.ylabel('Sales')
plt.grid(True)
plt.tight_layout()


plt.savefig("charts/monthly_sales_trend.png")
#plt.show()

decomposition = seasonal_decompose(monthly_sales['Sales'], model='additive')


fig = decomposition.plot()
fig.set_size_inches(12, 8)
#plt.show()
fig.savefig("charts/sales_decomposition.png")


rolling_mean = monthly_sales['Sales'].rolling(window=3).mean()
rolling_std = monthly_sales['Sales'].rolling(window=3).std()

plt.figure(figsize=(12,6))
plt.plot(monthly_sales['Sales'], label='Original')
plt.plot(rolling_mean, label='Rolling Mean (3 months)')
plt.plot(rolling_std, label='Rolling Std (3 months)')

plt.title('Rolling Mean & Standard Deviation')
plt.legend()
plt.grid(True)

plt.savefig("charts/rolling_statistics.png")
#plt.show()


result = adfuller(monthly_sales['Sales'])

print('ADF Statistic:', result[0])
print('p-value:', result[1])

monthly_sales_diff = monthly_sales['Sales'].diff().dropna()

result_diff = adfuller(monthly_sales_diff)

print('ADF Statistic (Differenced):', result_diff[0])
print('p-value (Differenced):', result_diff[1])

plt.figure(figsize=(12,6))
plt.plot(monthly_sales_diff)

plt.title('Differenced Sales (Stationary Data)')
plt.xlabel('Date')
plt.ylabel('Sales Difference')

plt.grid(True)
plt.savefig("charts/differenced_series.png")
#plt.show()

from statsmodels.tsa.arima.model import ARIMA

p = 1
d = 1
q = 1

ts_data = monthly_sales['Sales']
train_size = int(len(ts_data) * 0.8)
train, test = ts_data[:train_size], ts_data[train_size:]

print("Train size:", len(train))
print("Test size:", len(test))

model = ARIMA(train, order=(1, 1, 1))
model_fit = model.fit()
print(model_fit.summary())
with open("charts/arima_model_summary.txt", "w") as f:
    f.write(model_fit.summary().as_text())

    forecast = model_fit.forecast(steps=len(test))
    forecast.index = test.index
    forecast.head()

    plt.figure(figsize=(12,6))

plt.plot(train, label='Train')
plt.plot(test, label='Actual')
plt.plot(forecast, label='Forecast', linestyle='--')

plt.title('Sales Forecast vs Actual')
plt.xlabel('Date')
plt.ylabel('Sales')

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/forecast_vs_actual.png")
#plt.show()

future_forecast = model_fit.forecast(steps=12)
future_dates = pd.date_range(
    start=monthly_sales.index[-1],
    periods=13,
    freq='ME'
)[1:]
future_forecast.index = future_dates
plt.figure(figsize=(12,6))

plt.plot(monthly_sales['Sales'], label='Historical')
plt.plot(future_forecast, label='Future Forecast', linestyle='--')

plt.title('Future Sales Forecast (Next 12 Months)')
plt.xlabel('Date')
plt.ylabel('Sales')

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/future_forecast.png")
#plt.show()

from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

mae = mean_absolute_error(test, forecast)
print("MAE:", mae)
rmse = np.sqrt(mean_squared_error(test, forecast))
print("RMSE:", rmse)
with open("charts/model_evaluation.txt", "w") as f:
    f.write(f"MAE: {mae}\n")
    f.write(f"RMSE: {rmse}\n")
     
     
     
plt.figure(figsize=(14,7))

# Historical data
plt.plot(monthly_sales['Sales'], label='Historical Sales', color='blue')

# Test forecast
plt.plot(forecast, label='Test Forecast', linestyle='--', color='orange')

# Future forecast
plt.plot(future_forecast, label='Future Forecast (12 months)', linestyle='--', color='green')

plt.title('Sales Forecasting (ARIMA Model)', fontsize=16)
plt.xlabel('Date')
plt.ylabel('Sales')

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/final_forecast_visualization.png")
#plt.show()

plt.figure(figsize=(14,7))

plt.plot(monthly_sales['Sales'], label='Historical Sales')
plt.plot(future_forecast, label='Forecast (Next 12 Months)', linestyle='--')

plt.title('Projected Sales for the Next 12 Months', fontsize=16)
plt.xlabel('Date')
plt.ylabel('Sales')

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/business_forecast.png")
#plt.show()