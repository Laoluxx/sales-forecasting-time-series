
# Sales Forecasting using Time Series Analysis

## Project Overview

This project uses the Superstore dataset to forecast future sales using time series analysis in Python. The goal was to identify historical sales patterns, detect trend and seasonality, build a forecasting model, and generate business insights that could support planning and decision-making.

## Objectives

* Prepare sales data for time series analysis
* Analyze historical sales trends and seasonal patterns
* Build a forecasting model using ARIMA
* Evaluate model performance using error metrics
* Visualize historical and forecasted sales
* Translate findings into business recommendations

## Dataset

* **Dataset:** Superstore Sales Dataset
* **Target variable:** Sales
* **Time variable:** Order Date
* **Aggregation level:** Monthly sales

## Tools and Libraries

* Python
* Pandas
* Matplotlib
* Statsmodels
* Scikit-learn
* Jupyter Notebook

## Project Workflow

1. Data preparation and date indexing
2. Monthly sales aggregation
3. Exploratory time series analysis
4. Trend and seasonality decomposition
5. Stationarity testing and differencing
6. ARIMA model training
7. Forecasting future sales
8. Model evaluation
9. Visualization of forecast results
10. Business insight generation

## Key Analysis

The monthly sales series showed a clear upward trend over time with recurring fluctuations, suggesting seasonality in customer demand. Seasonal decomposition confirmed the presence of both trend and repeating seasonal behavior.

Stationarity testing showed that the original series was not stable enough for ARIMA, so first-order differencing was applied before modeling.

An ARIMA(1,1,1) model was trained on the historical monthly sales data. The model captured the general sales level and direction, but it struggled to reflect sharp spikes and seasonal peaks.

## Model Performance

* **MAE:** 22,608.93
* **RMSE:** 30,116.62

These results suggest that the model is useful for understanding overall sales direction, but it is less accurate during periods of high volatility. 

## Key Findings

* Sales showed an overall upward trend
* Seasonal patterns were present across the time series
* The ARIMA model produced relatively stable forecasts
* The model underfit sudden spikes and high-volatility periods
* Forecasting performance was moderate rather than highly precise

## Business Insights

* The company can use the forecast for high-level sales planning
* Inventory should be increased ahead of peak demand periods
* Marketing campaigns can be timed around seasonal sales peaks
* More advanced models may improve performance where volatility is high

## Limitations

* ARIMA did not fully capture strong seasonal spikes
* The model used only historical sales and excluded external factors
* Promotions, discounts, product mix, and regional effects were not included

## Future Improvements

* Test SARIMA for stronger seasonal modeling
* Compare ARIMA with Prophet
* Include external variables such as discounts or category-level sales
* Tune ARIMA parameters for better performance

## Project Outputs

* Monthly sales trend chart
* Seasonal decomposition plot
* Rolling statistics chart
* Forecast vs actual visualization
* 12-month future forecast
* Exported forecast CSV files

## Folder Structure

```text
Time_series_analysis/
├── Data/
├── charts/
├── outputs/
├── Time_Series_Analysis.py
└── README.md
```

## Conclusion

This project demonstrates a complete time series forecasting workflow, from data preparation to business interpretation. It shows practical skills in time series analysis, forecasting, evaluation, and communicating results for business use.

---
Author:
Olaoluwa Lawal, Lawalolaoluwa753@gmail.com

