# Data Analyst Portfolio: Beginner to Advanced Projects

---

## Overview

This guide outlines **5 progressive projects** that take you from **beginner to advanced** data analyst skills. Each project builds on the previous one, introducing new tools and techniques. By completing all 5, you'll have a **professional portfolio** ready for job applications.

**Timeline:** 3-6 months with consistent practice (10-15 hours/week)

---

## PROJECT 1: BEGINNER – Sales Data Dashboard (Excel + Power BI)

**Level:** Entry-level (Junior Data Analyst)  
**Duration:** 2-3 weeks  
**Tools:** Excel, Power BI  
**Skills Learned:** Data cleaning, PivotTables, basic Power BI dashboard, KPIs

### Business Problem

A small retail company needs a **monthly sales summary** to track revenue, identify top products, and monitor regional performance. They want a simple **dashboard** to view KPIs without complex analysis.

### Dataset

**Source:** Use Kaggle "Store Sales Sample Data" or create a simple CSV with:
- Date, Region, Product, Category, Quantity, Sales, Cost

**Size:** 1,000–5,000 rows (manageable in Excel)

### Steps

**1. Data Preparation in Excel**
- Import CSV into Excel
- Check for missing values and duplicates
- Create helper columns:
  - `Month` = TEXT(Date, "mmm")
  - `Year` = YEAR(Date)
  - `Profit` = Sales - Cost
  - `Profit Margin %` = Profit / Sales

**2. Excel Analysis**
- Create **PivotTable 1:** Sales by Month and Region
- Create **PivotTable 2:** Total Sales by Product Category
- Create **PivotTable 3:** Top 5 Products by Revenue
- Add **slicers** to filter by Region and Month

**3. Excel Charts**
- Line chart: Sales trend by month
- Bar chart: Sales by region
- Pie chart: Sales distribution by category

**4. Power BI Dashboard**
- Import cleaned Excel data
- Create **5 card visuals** for KPIs:
  - Total Sales
  - Total Profit
  - Profit Margin %
  - Total Orders
  - Average Order Value
- Add **line chart:** Monthly sales trend
- Add **column chart:** Sales by region
- Add **slicers** for Region and Month filters
- Apply professional theme and formatting

### Deliverables

1. **Cleaned Excel file** with PivotTables
2. **Power BI dashboard (.pbix)** with 3–4 pages
3. **1-page summary:** Key insights (e.g., "West region leads with 35% of sales; Q4 is strongest season")

### Why This Project

✓ Demonstrates **basic Excel and Power BI skills**  
✓ Shows ability to **clean and organize data**  
✓ Builds foundational **dashboard design** understanding  
✓ Quick win to **boost confidence**

---

## PROJECT 2: INTERMEDIATE – Customer Segmentation Analysis (SQL + Python + Power BI)

**Level:** Junior Data Analyst (6 months experience)  
**Duration:** 3-4 weeks  
**Tools:** SQL, Python (Pandas, NumPy, Matplotlib), Power BI  
**Skills Learned:** SQL joins, Python EDA, customer segmentation, advanced visualization

### Business Problem

An e-commerce company wants to **identify different customer groups** based on purchasing behavior (RFM analysis: Recency, Frequency, Monetary). They need:
- Who are the best customers?
- Which customers are at risk of churning?
- How should we tailor marketing for each segment?

### Dataset

**Source:** Kaggle "E-commerce Customer Data" or "Online Retail Dataset"

**Tables:**
- `customers` (Customer_ID, Name, Signup_Date, Country)
- `orders` (Order_ID, Customer_ID, Order_Date, Total_Amount)
- `order_items` (Order_Item_ID, Order_ID, Product_ID, Quantity, Price)

**Size:** 10,000–50,000 orders

### Steps

**Phase 1: SQL – Data Extraction & RFM Calculation**

```sql
-- Create RFM table
WITH RFM AS (
  SELECT
    c.Customer_ID,
    c.Name,
    c.Country,
    MAX(o.Order_Date) AS last_purchase_date,
    COUNT(DISTINCT o.Order_ID) AS frequency,
    SUM(o.Total_Amount) AS monetary_value,
    DATEDIFF(day, MAX(o.Order_Date), CAST(GETDATE() AS DATE)) AS recency_days
  FROM customers c
  LEFT JOIN orders o ON c.Customer_ID = o.Customer_ID
  GROUP BY c.Customer_ID, c.Name, c.Country
)
SELECT *
FROM RFM
ORDER BY monetary_value DESC;
```

**Phase 2: Python – Segmentation & Analysis**

```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns

# Load RFM data from SQL
df = pd.read_sql("SELECT * FROM RFM", connection)

# RFM Scoring (1-5 scale)
df['R_Score'] = pd.qcut(df['recency_days'], 5, labels=[5,4,3,2,1])
df['F_Score'] = pd.qcut(df['frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
df['M_Score'] = pd.qcut(df['monetary_value'], 5, labels=[1,2,3,4,5])

# Calculate RFM Score
df['RFM_Score'] = df['R_Score'].astype(int) + df['F_Score'].astype(int) + df['M_Score'].astype(int)

# K-Means Clustering (4 segments)
scaler = StandardScaler()
features = scaler.fit_transform(df[['recency_days', 'frequency', 'monetary_value']])
kmeans = KMeans(n_clusters=4, random_state=42)
df['Segment'] = kmeans.fit_predict(features)

# Label segments
segment_labels = {
    0: 'Champions',      # High R, F, M
    1: 'At Risk',        # Low R (inactive)
    2: 'Loyal',          # High F, M
    3: 'New'             # Recent signup
}
df['Segment_Name'] = df['Segment'].map(segment_labels)

# Analysis
segment_summary = df.groupby('Segment_Name').agg({
    'Customer_ID': 'count',
    'recency_days': 'mean',
    'frequency': 'mean',
    'monetary_value': 'mean'
}).round(2)

print(segment_summary)

# Visualizations
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 1. Segment Distribution
df['Segment_Name'].value_counts().plot(kind='bar', ax=axes[0,0], color='skyblue')
axes[0,0].set_title('Customer Count by Segment')

# 2. Average Monetary Value by Segment
df.groupby('Segment_Name')['monetary_value'].mean().plot(kind='bar', ax=axes[0,1], color='lightcoral')
axes[0,1].set_title('Avg Monetary Value by Segment')

# 3. Recency vs Monetary (scatter)
for segment in df['Segment_Name'].unique():
    segment_data = df[df['Segment_Name'] == segment]
    axes[1,0].scatter(segment_data['recency_days'], segment_data['monetary_value'], 
                      label=segment, alpha=0.6)
axes[1,0].set_xlabel('Recency (Days)')
axes[1,0].set_ylabel('Monetary Value ($)')
axes[1,0].set_title('Recency vs Monetary Value')
axes[1,0].legend()

# 4. Frequency Distribution by Segment
df.boxplot(column='frequency', by='Segment_Name', ax=axes[1,1])
axes[1,1].set_title('Purchase Frequency by Segment')

plt.tight_layout()
plt.savefig('customer_segmentation_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# Export segmented data
df.to_csv('customer_segments.csv', index=False)
```

**Phase 3: Power BI Dashboard – Segmentation Insights**

Create a **4-page Power BI dashboard:**

**Page 1 – Segment Overview**
- Card visuals: Total Customers, Number of Segments
- Donut chart: Customer distribution by segment
- Key metric: Revenue from each segment

**Page 2 – RFM Analysis**
- Scatter plot: Recency vs Monetary (colored by segment)
- Bar chart: Avg Frequency by segment
- Table: Top 10 customers by RFM score

**Page 3 – Champions & At-Risk**
- Table: Top 20 Champions (candidates for loyalty program)
- Table: At-Risk customers (candidates for win-back campaign)
- KPI: Revenue at risk from At-Risk segment

**Page 4 – Geographic Distribution**
- Map: Customers by country and segment
- Filter: Segment selector

### Key Insights (Example)

- **Champions (20% of customers):** Generate 60% of revenue. Focus on retention & upselling.
- **At Risk (15%):** Inactive for 6+ months. Launch re-engagement campaign.
- **Loyal (35%):** High repeat purchases. Good candidate for subscription model.
- **New (30%):** Convert to repeat customers with targeted offers.

### Deliverables

1. **SQL queries** exported as `.sql` file
2. **Python Jupyter notebook** with EDA, clustering, and visualizations
3. **Power BI dashboard** with segmentation insights
4. **Recommendations doc** (1–2 pages) with marketing strategies per segment

### Why This Project

✓ Combines **SQL + Python + Power BI** (all major tools)  
✓ Introduces **data clustering and segmentation** (valuable skill)  
✓ Shows **business problem-solving** (marketing application)  
✓ Demonstrates **intermediate statistical thinking** (RFM scores)

---

## PROJECT 3: INTERMEDIATE-ADVANCED – Time Series Forecasting (Python + Advanced SQL + Tableau)

**Level:** Intermediate Data Analyst (1 year experience)  
**Duration:** 4-5 weeks  
**Tools:** SQL, Python (Pandas, Scikit-learn, Statsmodels), Tableau  
**Skills Learned:** Time series analysis, trend decomposition, ARIMA forecasting, advanced Tableau

### Business Problem

A retail company needs to **forecast monthly sales** for the next 12 months to:
- Plan inventory and procurement
- Set realistic sales targets
- Identify seasonal patterns

### Dataset

**Source:** Use your own previous sales data OR Kaggle "Sales Time Series Data"

**Requirements:**
- At least **2 years of daily/weekly/monthly data**
- Columns: Date, Sales, Category (optional)

### Steps

**Phase 1: Advanced SQL – Time Series Data Preparation**

```sql
-- Create time series with trend and seasonality indicators
WITH monthly_sales AS (
  SELECT
    DATETRUNC('month', order_date) AS month,
    SUM(sales) AS total_sales,
    COUNT(DISTINCT order_id) AS num_orders,
    SUM(quantity) AS total_quantity
  FROM orders
  GROUP BY DATETRUNC('month', order_date)
),
with_lags AS (
  SELECT
    month,
    total_sales,
    num_orders,
    LAG(total_sales, 1) OVER (ORDER BY month) AS prev_month_sales,
    LAG(total_sales, 12) OVER (ORDER BY month) AS same_month_last_year,
    ROW_NUMBER() OVER (ORDER BY month) AS month_num
  FROM monthly_sales
)
SELECT *
FROM with_lags
ORDER BY month;
```

**Phase 2: Python – Time Series Analysis & Forecasting**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings
warnings.filterwarnings('ignore')

# Load sales data
df = pd.read_csv('monthly_sales.csv', parse_dates=['month'])
df.set_index('month', inplace=True)
df = df.sort_index()

# Step 1: Visualize Time Series
fig, axes = plt.subplots(2, 2, figsize=(14, 8))

# Plot original series
df['total_sales'].plot(ax=axes[0, 0], title='Monthly Sales', color='blue', marker='o')
axes[0, 0].set_ylabel('Sales ($)')

# Plot ACF and PACF to identify ARIMA parameters
plot_acf(df['total_sales'].dropna(), ax=axes[0, 1], lags=20)
plot_pacf(df['total_sales'].dropna(), ax=axes[1, 0], lags=20)

# Step 2: Seasonal Decomposition
decomposition = seasonal_decompose(df['total_sales'], model='additive', period=12)

fig, axes = plt.subplots(4, 1, figsize=(12, 10))
df['total_sales'].plot(ax=axes[0], title='Original')
decomposition.trend.plot(ax=axes[1], title='Trend')
decomposition.seasonal.plot(ax=axes[2], title='Seasonality')
decomposition.resid.plot(ax=axes[3], title='Residuals')
plt.tight_layout()
plt.savefig('time_series_decomposition.png', dpi=300)
plt.show()

# Step 3: ARIMA Modeling
# Use ACF/PACF plots to determine (p, d, q)
# Example: (1, 1, 1) - adjust based on your data
model = ARIMA(df['total_sales'], order=(1, 1, 1))
fitted_model = model.fit()
print(fitted_model.summary())

# Step 4: Train-Test Split & Validation
train_size = int(len(df) * 0.8)
train, test = df['total_sales'][:train_size], df['total_sales'][train_size:]

# Refit on training data
model = ARIMA(train, order=(1, 1, 1))
fitted = model.fit()

# Predict on test set
forecast_test = fitted.get_forecast(steps=len(test))
forecast_ci = forecast_test.conf_int()

# Calculate MAE and RMSE
mae = mean_absolute_error(test, forecast_test.predicted_mean)
rmse = np.sqrt(mean_squared_error(test, forecast_test.predicted_mean))
print(f"MAE: {mae:.2f}, RMSE: {rmse:.2f}")

# Step 5: Forecast Next 12 Months
forecast_steps = 12
forecast_full = fitted_model.get_forecast(steps=forecast_steps)
forecast_df = forecast_full.summary_frame()

# Plot forecast
fig, ax = plt.subplots(figsize=(12, 6))
df['total_sales'].plot(ax=ax, label='Historical Sales', marker='o')
ax.plot(forecast_df.index, forecast_df['mean'], label='Forecast', color='red', marker='o')
ax.fill_between(forecast_df.index,
                 forecast_df['mean_ci_lower'],
                 forecast_df['mean_ci_upper'],
                 color='pink', alpha=0.3, label='95% Confidence Interval')
ax.set_xlabel('Date')
ax.set_ylabel('Sales ($)')
ax.set_title('Sales Forecast (Next 12 Months)')
ax.legend()
plt.tight_layout()
plt.savefig('sales_forecast.png', dpi=300)
plt.show()

# Export forecast
forecast_df.to_csv('sales_forecast_12months.csv')
```

**Phase 3: Tableau Dashboard – Forecasting Insights**

**Page 1 – Historical Trend**
- Line chart: Monthly sales with trend line
- Year-over-year comparison

**Page 2 – Seasonality & Decomposition**
- Line charts showing trend, seasonal, and residual components
- Heatmap: Month × Year (to show seasonal patterns)

**Page 3 – Forecast & Confidence Interval**
- Dual-axis chart: Historical sales + forecast with upper/lower bounds
- Parameter: Forecast horizon selector (6, 12, or 24 months)

**Page 4 – Model Accuracy**
- Table: Actual vs Predicted for test period
- KPI: MAE and RMSE
- Scatter plot: Actual vs Predicted (residual analysis)

### Key Insights (Example)

- **Seasonality:** Sales peak in November–December (holiday season) by ~25%.
- **Trend:** Overall sales growing 8% YoY.
- **Forecast:** Projected sales for next 12 months with 95% confidence intervals.
- **Risk:** If actual < lower bound, investigate causes (pricing, competition, etc.).

### Deliverables

1. **SQL script** for time series data prep
2. **Python Jupyter notebook** with EDA, decomposition, and ARIMA model
3. **Tableau dashboard** with forecast visualization
4. **Forecast table** (CSV) with predicted values, upper/lower bounds
5. **Interpretation doc** (1–2 pages) explaining forecast methodology and confidence levels

### Why This Project

✓ Demonstrates **advanced statistics** (time series, ARIMA)  
✓ Shows **real-world forecasting** (business critical)  
✓ Combines multiple tools in **end-to-end workflow**  
✓ Introduces **uncertainty quantification** (confidence intervals)

---

## PROJECT 4: ADVANCED – Predictive Analytics & ML Classification (Python + Advanced SQL + Looker/Tableau)

**Level:** Senior Data Analyst / Junior Data Scientist (2+ years)  
**Duration:** 5-6 weeks  
**Tools:** SQL, Python (Scikit-learn, XGBoost, SHAP), Looker or Advanced Tableau  
**Skills Learned:** Feature engineering, model building, hyperparameter tuning, model interpretability, business impact

### Business Problem

A bank wants to **predict customer churn** to:
- Identify at-risk customers before they leave
- Allocate retention budgets to high-risk segments
- Understand key drivers of churn

**Target:** Binary classification (Churn = Yes/No)

### Dataset

**Source:** Kaggle "Bank Customer Churn" Dataset

**Columns:** Age, Tenure, Balance, Credit_Score, Active_Member, Salary, Products, etc.

**Size:** 10,000–100,000 customer records

### Steps

**Phase 1: Advanced SQL – Feature Engineering at Scale**

```sql
-- Create comprehensive feature set
WITH customer_metrics AS (
  SELECT
    c.customer_id,
    c.age,
    c.tenure_months,
    c.credit_score,
    c.salary,
    c.active_member,
    -- Transaction features
    COUNT(DISTINCT t.transaction_id) AS num_transactions,
    SUM(t.amount) AS total_transaction_value,
    AVG(t.amount) AS avg_transaction_amount,
    MAX(DATEDIFF(day, t.transaction_date, GETDATE())) AS days_since_last_txn,
    -- Product usage
    COUNT(DISTINCT p.product_id) AS num_products,
    -- Churn label (target variable)
    CASE WHEN c.is_churned = 1 THEN 1 ELSE 0 END AS churn_label
  FROM customers c
  LEFT JOIN transactions t ON c.customer_id = t.customer_id
  LEFT JOIN customer_products p ON c.customer_id = p.customer_id
  GROUP BY c.customer_id, c.age, c.tenure_months, c.credit_score, c.salary, c.active_member, c.is_churned
)
SELECT *
FROM customer_metrics
WHERE customer_id IS NOT NULL;
```

**Phase 2: Python – Model Building & Tuning**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (classification_report, confusion_matrix, 
                             roc_auc_score, roc_curve, precision_recall_curve)
import shap
import warnings
warnings.filterwarnings('ignore')

# Load data
df = pd.read_csv('customer_churn.csv')

# Step 1: Exploratory Data Analysis
print(f"Dataset shape: {df.shape}")
print(f"Churn rate: {df['churn'].mean():.2%}")

# Visualize churn distribution
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
df['churn'].value_counts().plot(kind='bar', color=['green', 'red'])
plt.title('Churn Distribution')

plt.subplot(1, 2, 2)
df.groupby('churn')['age'].hist(bins=20, alpha=0.7)
plt.title('Age Distribution by Churn')
plt.tight_layout()
plt.savefig('eda_churn.png', dpi=300)
plt.show()

# Step 2: Feature Preprocessing
# Identify categorical and numerical columns
categorical = df.select_dtypes(include=['object']).columns.tolist()
numerical = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
numerical.remove('churn')  # Remove target

# Encode categorical variables
le_dict = {}
for col in categorical:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    le_dict[col] = le

# Handle missing values
df = df.fillna(df.mean())

# Separate features and target
X = df.drop('churn', axis=1)
y = df['churn']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Standardize features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Step 3: Model Building - Compare Multiple Algorithms
models = {
    'Logistic Regression': LogisticRegression(random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'Gradient Boosting': GradientBoostingClassifier(random_state=42),
    'XGBoost': XGBClassifier(random_state=42, use_label_encoder=False)
}

model_performance = {}
for model_name, model in models.items():
    # Train
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    auc = roc_auc_score(y_test, y_pred_proba)
    model_performance[model_name] = {'model': model, 'auc': auc, 'y_pred': y_pred, 'y_pred_proba': y_pred_proba}
    
    print(f"\n{model_name}:")
    print(f"  AUC-ROC: {auc:.4f}")
    print(classification_report(y_test, y_pred, target_names=['No Churn', 'Churn']))

# Step 4: Hyperparameter Tuning (for best model - e.g., XGBoost)
print("\nTuning XGBoost...")
param_grid = {
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.05, 0.1],
    'n_estimators': [100, 200, 300]
}
grid_search = GridSearchCV(XGBClassifier(random_state=42), param_grid, cv=5, scoring='roc_auc', n_jobs=-1)
grid_search.fit(X_train_scaled, y_train)

best_model = grid_search.best_estimator_
best_auc = grid_search.best_score_
print(f"Best Parameters: {grid_search.best_params_}")
print(f"Best AUC: {best_auc:.4f}")

# Step 5: Model Evaluation
y_pred_best = best_model.predict(X_test_scaled)
y_pred_proba_best = best_model.predict_proba(X_test_scaled)[:, 1]

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred_best)
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.savefig('confusion_matrix.png', dpi=300)
plt.show()

# ROC Curve
fpr, tpr, _ = roc_curve(y_test, y_pred_proba_best)
plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, label=f'AUC = {roc_auc_score(y_test, y_pred_proba_best):.4f}')
plt.plot([0, 1], [0, 1], 'k--', label='Random')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('ROC Curve')
plt.legend()
plt.savefig('roc_curve.png', dpi=300)
plt.show()

# Step 6: Feature Importance & SHAP Explainability
# Feature Importance from XGBoost
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': best_model.feature_importances_
}).sort_values('importance', ascending=False)

plt.figure(figsize=(10, 6))
plt.barh(feature_importance['feature'][:10], feature_importance['importance'][:10])
plt.xlabel('Importance')
plt.title('Top 10 Feature Importances')
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300)
plt.show()

# SHAP values (model explainability)
explainer = shap.TreeExplainer(best_model)
shap_values = explainer.shap_values(X_test_scaled)

plt.figure(figsize=(10, 6))
shap.summary_plot(shap_values[1], X_test_scaled, feature_names=X.columns, show=False)
plt.savefig('shap_summary.png', dpi=300, bbox_inches='tight')
plt.show()

# Step 7: Export Predictions
results_df = pd.DataFrame({
    'customer_id': X_test.index,
    'actual_churn': y_test.values,
    'predicted_churn': y_pred_best,
    'churn_probability': y_pred_proba_best
})
results_df['risk_segment'] = pd.cut(results_df['churn_probability'], 
                                     bins=[0, 0.3, 0.6, 1.0],
                                     labels=['Low Risk', 'Medium Risk', 'High Risk'])
results_df.to_csv('churn_predictions.csv', index=False)

print("\nPredictions exported to 'churn_predictions.csv'")
```

**Phase 3: Advanced Tableau/Looker Dashboard – Model Results & Actionability**

**Page 1 – Model Performance**
- KPIs: Accuracy, Precision, Recall, AUC-ROC
- Confusion matrix heatmap
- ROC curve

**Page 2 – Risk Segmentation**
- Donut chart: Distribution of customers by risk segment
- Table: High-risk customers with churn probability
- KPI: Expected revenue at risk if high-risk customers churn

**Page 3 – Feature Importance**
- Horizontal bar chart: Top 10 features driving churn
- SHAP summary plot (if possible in Tableau/Looker) or embedded image

**Page 4 – Actionable Insights**
- Filter: Risk segment selector
- Table: Top 20 at-risk customers with demographics
- Recommendation: Suggested retention actions (discount, product upgrade, personal call)

### Key Business Insights (Example)

- **Model Performance:** AUC-ROC of 0.85 indicates strong predictive power.
- **Key Churn Drivers:** Age, tenure, and num_products are top 3 factors.
- **High-Risk Segment:** ~8% of customers (800 out of 10k) have >70% churn probability. Potential revenue loss: $500k.
- **Actionable Insight:** Customers with <2 products and <2 years tenure are 3x more likely to churn. Target these for product upsell.

### Deliverables

1. **SQL script** for feature engineering
2. **Python Jupyter notebook** with EDA, modeling, and hyperparameter tuning
3. **SHAP explainability** visualizations (feature importance, SHAP plots)
4. **Tableau/Looker dashboard** with model results and risk segmentation
5. **Business report** (2–3 pages) with findings, model performance, and retention recommendations
6. **Predictions CSV** (customer IDs, churn probability, risk segment)

### Why This Project

✓ Demonstrates **machine learning** skills (classification, tuning, validation)  
✓ Shows **model explainability** (SHAP, feature importance)  
✓ Bridges **analytics to action** (business-driven recommendations)  
✓ Portfolio centerpiece for **senior analyst/data scientist roles**

---

## PROJECT 5: ADVANCED – End-to-End Big Data Analytics Pipeline (Cloud + Advanced Tools)

**Level:** Senior Data Analyst / Data Engineering (2-3+ years)  
**Duration:** 6-8 weeks  
**Tools:** Python, SQL, Spark (PySpark) or BigQuery, Cloud (AWS/GCP/Azure), Airflow (optional), Advanced BI Tool  
**Skills Learned:** Distributed computing, data pipeline orchestration, cloud analytics, real-time dashboards

### Business Problem

A fast-growing SaaS company needs to process **millions of user events** daily from multiple sources (web, mobile, API) to:
- Track user engagement in real-time
- Detect anomalies (sudden spike/drop in activity)
- Build automated alerting for business stakeholders

### Dataset

**Source:** Simulate or use public BigQuery datasets (Google Analytics, Stack Overflow, etc.)

**Data streams:**
- User events (10M+ daily rows)
- User profiles (100k+ users)
- Product activity logs

### Steps

**Phase 1: Data Engineering – Ingestion & Transformation Pipeline**

Using **Google BigQuery** (serverless data warehouse):

```sql
-- Create staging tables for raw events
CREATE TABLE `project.dataset.raw_events` (
  event_id STRING,
  user_id STRING,
  event_type STRING,
  event_timestamp TIMESTAMP,
  device_type STRING,
  country STRING,
  event_properties JSON
);

-- Transform raw events into clean daily aggregates
CREATE OR REPLACE TABLE `project.dataset.daily_engagement` AS
SELECT
  DATE(event_timestamp) AS event_date,
  user_id,
  COUNT(DISTINCT event_id) AS num_events,
  COUNT(DISTINCT CASE WHEN event_type = 'page_view' THEN event_id END) AS page_views,
  COUNT(DISTINCT CASE WHEN event_type = 'click' THEN event_id END) AS clicks,
  COUNT(DISTINCT device_type) AS num_devices,
  COUNT(DISTINCT country) AS num_countries,
  MIN(event_timestamp) AS first_event,
  MAX(event_timestamp) AS last_event
FROM `project.dataset.raw_events`
GROUP BY event_date, user_id;

-- Create a user cohort analysis table
CREATE OR REPLACE TABLE `project.dataset.user_cohorts` AS
WITH first_activity AS (
  SELECT
    user_id,
    MIN(DATE(event_timestamp)) AS cohort_date
  FROM `project.dataset.raw_events`
  GROUP BY user_id
)
SELECT
  u.user_id,
  fa.cohort_date,
  DATE_TRUNC(fa.cohort_date, MONTH) AS cohort_month,
  DATE_DIFF(DATE(u.event_timestamp), fa.cohort_date, DAY) AS days_since_signup
FROM `project.dataset.raw_events` u
JOIN first_activity fa ON u.user_id = fa.user_id;

-- Anomaly detection: Find days with unusual activity
CREATE OR REPLACE TABLE `project.dataset.anomaly_alerts` AS
WITH daily_stats AS (
  SELECT
    event_date,
    SUM(num_events) AS total_events,
    COUNT(DISTINCT user_id) AS active_users,
    AVG(num_events) OVER (ORDER BY event_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS avg_events_7d
  FROM `project.dataset.daily_engagement`
  GROUP BY event_date
)
SELECT
  event_date,
  total_events,
  active_users,
  avg_events_7d,
  ROUND(100 * (total_events - avg_events_7d) / avg_events_7d, 2) AS pct_change,
  CASE 
    WHEN ABS(total_events - avg_events_7d) > 2 * STDDEV(total_events) OVER (ORDER BY event_date ROWS BETWEEN 30 PRECEDING AND CURRENT ROW)
    THEN 'ALERT'
    ELSE 'NORMAL'
  END AS status
FROM daily_stats
ORDER BY event_date DESC;
```

**Phase 2: Python – Advanced Analytics & Anomaly Detection**

```python
import pandas as pd
import numpy as np
from google.cloud import bigquery
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
import warnings
warnings.filterwarnings('ignore')

# Initialize BigQuery client
client = bigquery.Client()

# Query data from BigQuery
query = """
  SELECT *
  FROM `project.dataset.daily_engagement`
  WHERE event_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 180 DAY)
  ORDER BY event_date DESC
"""
df = client.query(query).to_dataframe()

# Step 1: Exploratory Analysis
print(f"Dataset shape: {df.shape}")
print(f"\nBasic statistics:")
print(df[['num_events', 'page_views', 'clicks']].describe())

# Visualize trends
fig, axes = plt.subplots(2, 2, figsize=(14, 8))

# Total events trend
df.groupby('event_date')['num_events'].sum().plot(ax=axes[0, 0], title='Total Events by Day')
axes[0, 0].set_ylabel('Events')

# Active users trend
df.groupby('event_date')['user_id'].nunique().plot(ax=axes[0, 1], title='Active Users by Day')
axes[0, 1].set_ylabel('Users')

# Events per user
df['events_per_user'] = df['num_events'] / df.groupby('event_date')['user_id'].transform('nunique')
df['events_per_user'].plot(ax=axes[1, 0], title='Avg Events per User')

# Distribution of events
df['num_events'].hist(bins=50, ax=axes[1, 1])
axes[1, 1].set_title('Distribution of Events per User')

plt.tight_layout()
plt.savefig('engagement_trends.png', dpi=300)
plt.show()

# Step 2: Anomaly Detection using Isolation Forest
features_for_anomaly = df[['num_events', 'page_views', 'clicks']].fillna(0)
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features_for_anomaly)

iso_forest = IsolationForest(contamination=0.05, random_state=42)
df['anomaly'] = iso_forest.fit_predict(scaled_features)
df['anomaly_label'] = df['anomaly'].apply(lambda x: 'Anomaly' if x == -1 else 'Normal')

print(f"\nAnomalies detected: {(df['anomaly'] == -1).sum()} out of {len(df)} users")

# Step 3: Cohort Analysis
cohort_query = """
  SELECT
    cohort_month,
    days_since_signup,
    COUNT(DISTINCT user_id) AS num_users
  FROM `project.dataset.user_cohorts`
  WHERE days_since_signup <= 90
  GROUP BY cohort_month, days_since_signup
  ORDER BY cohort_month, days_since_signup
"""
cohort_df = client.query(cohort_query).to_dataframe()
cohort_pivot = cohort_df.pivot(index='cohort_month', columns='days_since_signup', values='num_users')

# Retention table (% of cohort retained)
cohort_retention = cohort_pivot.divide(cohort_pivot.iloc[:, 0], axis=0) * 100

plt.figure(figsize=(12, 8))
sns.heatmap(cohort_retention, annot=False, cmap='RdYlGn', cbar_kws={'label': 'Retention %'})
plt.title('Cohort Retention Heatmap (0-90 Days)')
plt.xlabel('Days Since Signup')
plt.ylabel('Cohort Month')
plt.tight_layout()
plt.savefig('cohort_retention.png', dpi=300)
plt.show()

# Step 4: Export results
df.to_csv('engagement_with_anomalies.csv', index=False)
print("\nResults exported to 'engagement_with_anomalies.csv'")
```

**Phase 3: Real-Time Dashboard (Looker / Advanced Power BI)**

**Page 1 – Real-Time Monitoring**
- KPIs updated every hour:
  - Active Users (current hour, 24h change)
  - Total Events (current hour, 24h change)
  - Avg Events per User
  - Page Views
- Trend line: Hourly active users (last 7 days)
- Status indicator: GREEN (normal) / YELLOW (warning) / RED (anomaly)

**Page 2 – Anomaly Detection & Alerts**
- Table: Top 20 users with unusual engagement (sorted by anomaly score)
- Alert timeline: When anomalies were detected
- Filter: Date range and anomaly type (spike / drop)

**Page 3 – Cohort Retention**
- Heatmap: Retention % by cohort month and days since signup
- Summary stat: Day 30 retention rate
- Benchmark: Compare against target retention %

**Page 4 – Engagement Metrics by Segment**
- Bar chart: Avg events by device type, country, user segment
- Filter: Country, device type, date range
- Drilldown: View individual user details

### Key Business Insights (Example)

- **Engagement Trend:** Daily active users have grown 25% MoM, but engagement per user is down 8%.
- **Anomaly Alert:** Spike detected on Dec 5th (2x normal activity) – caused by marketing campaign.
- **Cohort Insight:** Q3 2024 cohort has 45% 30-day retention (below target of 60%).
- **Geographic:** Users from US have highest engagement; India segment needs attention.

### Deliverables

1. **SQL/BigQuery scripts** for ETL pipeline
2. **Python Jupyter notebook** with EDA and anomaly detection
3. **Real-time Looker/Power BI dashboard**
4. **Data pipeline documentation** (architecture, refresh schedule, alerts)
5. **Business insights report** (2–3 pages) with recommendations for engagement improvement

### Why This Project

✓ Demonstrates **big data and cloud skills** (BigQuery, Spark)  
✓ Shows **real-time analytics capability** (production-grade dashboard)  
✓ Covers **end-to-end data engineering** (pipeline, transformation, monitoring)  
✓ **Senior/Lead analyst** portfolio piece

---

## Summary: Portfolio Progression Table

| **Project** | **Level** | **Duration** | **Key Tools** | **Skills Developed** | **When to Apply** |
|---|---|---|---|---|---|
| **1. Sales Dashboard** | Beginner | 2-3 weeks | Excel, Power BI | Data cleaning, PivotTables, basic dashboards | Entry-level analyst roles |
| **2. Customer Segmentation** | Intermediate | 3-4 weeks | SQL, Python, Power BI | RFM analysis, clustering, customer insights | Junior analyst (6 mo exp) |
| **3. Time Series Forecasting** | Intermediate-Advanced | 4-5 weeks | SQL, Python, Tableau | Time series, ARIMA, trend analysis, Tableau | Analyst with 1 year exp |
| **4. Churn Prediction** | Advanced | 5-6 weeks | Python (ML), SQL, Tableau | Classification, XGBoost, SHAP, feature importance | Senior analyst / 2 years exp |
| **5. Big Data Pipeline** | Advanced | 6-8 weeks | BigQuery, Python, Looker | Cloud analytics, real-time dashboards, ETL | Lead analyst / 2-3 years exp |

---

## How to Present Your Portfolio

### For Job Applications

1. **Create a portfolio website** (GitHub Pages, Notion, or Carrd)
2. **Organize projects** with clear sections:
   - Project overview (1–2 paragraphs)
   - Business problem & solution
   - Tools used
   - Key insights
   - GitHub repo link (with clean code)
   - Live dashboard link (if possible)

3. **Update resume** with portfolio section:
   > **Projects**
   > - **Retail Sales Dashboard** | Excel, Power BI | Analyzed 50k transactions; identified top-performing regions contributing 35% of revenue
   > - **Customer Segmentation** | SQL, Python, Power BI | RFM clustering of 10k customers; identified 4 segments for targeted marketing
   > - **Sales Forecasting** | Python (ARIMA), Tableau | Built time series model with RMSE of $2,500; 12-month forecast with confidence intervals
   > - **Churn Prediction** | Python (XGBoost), Tableau | Classification model with AUC-ROC 0.85; identified 800 at-risk customers worth $500k retention investment
   > - **Real-Time Analytics Pipeline** | BigQuery, Python, Looker | Designed ETL pipeline for 10M daily events; built real-time engagement dashboard

### LinkedIn Profile Highlights

Add project links to LinkedIn under "Featured" section. Write compelling post showcasing each project:
> "Built a customer segmentation model identifying 4 customer groups using RFM analysis and K-Means clustering. The Champions segment (20% of customers) generates 60% of revenue. Recommendations: focus retention efforts on this group. Tools: SQL, Python, Power BI."

### Interview Preparation

Be ready to discuss:
- **Why you chose each project** (business relevance)
- **Technical decisions** (why XGBoost over Random Forest?)
- **Challenges faced** (handling imbalanced data, missing values, etc.)
- **Results & impact** (business metrics, not just technical metrics)
- **What you learned** (tools, methodologies, domain knowledge)

---

## Timeline to Completion

| **Month** | **Projects** | **Hours/Week** | **Outcome** |
|---|---|---|---|
| **Month 1** | Project 1 (Beginner) | 8-10 | Excel + Power BI portfolio piece |
| **Month 2** | Project 2 (Intermediate) | 12-15 | SQL + Python + BI demonstrator |
| **Month 3** | Project 3 (Intermediate-Adv) | 12-15 | Time series forecasting expertise |
| **Month 4-5** | Project 4 (Advanced) | 15-20 | Machine learning portfolio hero |
| **Month 6+** | Project 5 (Advanced) | 20-25 | Big data + cloud skills |

**Total commitment:** 3-6 months at 10-20 hours/week = **Complete portfolio of 5 projects**

---

## Resources & Datasets

### Datasets
- **Kaggle:** kaggle.com/datasets (search "sales," "churn," "customer")
- **BigQuery Public Datasets:** console.cloud.google.com/bigquery (Google Analytics, Stack Overflow)
- **UCI Machine Learning:** archive.ics.uci.edu
- **Towards Data Science:** Curated datasets in articles

### Tools (Free Tier)
- **BigQuery:** 1 TB free query/month
- **Google Sheets:** Free Excel alternative with SQL-like queries
- **Tableau Public:** Free dashboard hosting (public)
- **Power BI Desktop:** Free (local) + free online embedding for portfolios
- **Python:** Jupyter, Google Colab (free)

### Learning Resources
- **SQL:** Mode Analytics SQL Tutorial, LeetCode Database
- **Python:** DataCamp, Coursera, Real Python
- **Statistics:** StatQuest (YouTube), Coursera Statistics courses
- **Machine Learning:** Andrew Ng's ML course, Fast.ai
- **Dashboard Design:** Tableau Public gallery, Power BI showcase

---

## Final Tips

1. **Focus on quality over quantity:** 3 well-executed projects > 10 rushed ones
2. **Explain your logic:** Comments in code, dashboards with descriptions
3. **Show business impact:** "Revenue opportunity: $500k" vs. "AUC = 0.85"
4. **Keep code clean:** Use meaningful variable names, document functions
5. **Update regularly:** Refresh projects quarterly as you learn new techniques
6. **Connect with others:** Share on LinkedIn, attend data meetups, get feedback

**Good luck with your data analyst journey! 🚀**