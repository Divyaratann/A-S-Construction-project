#!/usr/bin/env python3
"""
AI-Powered Sales Forecasting Dashboard
Superstore Sales Analysis and Prediction

This script implements a comprehensive sales forecasting solution using machine learning techniques.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Visualization
import matplotlib.pyplot as plt
import seaborn as sns

# Machine Learning
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb

# Set style for better visualizations
plt.style.use('default')
sns.set_palette("husl")

def main():
    print("Starting AI-Powered Sales Forecasting Analysis...")
    print("=" * 60)
    
    # Load the dataset
    print("\nLoading dataset...")
    df = pd.read_csv('superstore_dataset.csv')
    print(f"Dataset shape: {df.shape}")
    
    # Data preprocessing
    print("\nPreprocessing data...")
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    
    # Create time-based features
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Quarter'] = df['Order Date'].dt.quarter
    df['DayOfWeek'] = df['Order Date'].dt.dayofweek
    df['DayOfMonth'] = df['Order Date'].dt.day
    df['WeekOfYear'] = df['Order Date'].dt.isocalendar().week
    
    # Create seasonal indicators
    def get_season(month):
        if month in [12, 1, 2]:
            return 'Winter'
        elif month in [3, 4, 5]:
            return 'Spring'
        elif month in [6, 7, 8]:
            return 'Summer'
        else:
            return 'Fall'
    
    df['Season'] = df['Month'].apply(get_season)
    
    # Create holiday indicators
    def is_holiday_season(month, day):
        if month == 11 and day >= 20:  # Black Friday
            return 1
        elif month == 12:  # Christmas season
            return 1
        elif month in [8, 9]:  # Back to school
            return 1
        else:
            return 0
    
    df['IsHolidaySeason'] = df.apply(lambda x: is_holiday_season(x['Month'], x['DayOfMonth']), axis=1)
    
    # Encode categorical variables
    le_segment = LabelEncoder()
    le_category = LabelEncoder()
    le_region = LabelEncoder()
    le_season = LabelEncoder()
    
    df['Segment_Encoded'] = le_segment.fit_transform(df['Segment'])
    df['Category_Encoded'] = le_category.fit_transform(df['Category'])
    df['Region_Encoded'] = le_region.fit_transform(df['Region'])
    df['Season_Encoded'] = le_season.fit_transform(df['Season'])
    
    print("Feature engineering complete!")
    
    # Prepare data for ML models
    print("\nPreparing data for machine learning...")
    feature_columns = [
        'Year', 'Month', 'Quarter', 'DayOfWeek', 'DayOfMonth', 'WeekOfYear',
        'Segment_Encoded', 'Category_Encoded', 'Region_Encoded', 'Season_Encoded',
        'IsHolidaySeason', 'Quantity', 'Discount'
    ]
    
    X = df[feature_columns]
    y = df['Sales']
    
    # Split data for time series (use last 20% for testing)
    split_index = int(len(X) * 0.8)
    X_train, X_test = X[:split_index], X[split_index:]
    y_train, y_test = y[:split_index], y[split_index:]
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print(f"Training set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Train XGBoost model
    print("\nTraining XGBoost Model...")
    xgb_model = xgb.XGBRegressor(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    
    xgb_model.fit(X_train_scaled, y_train)
    y_pred_xgb = xgb_model.predict(X_test_scaled)
    
    # Calculate metrics
    mae_xgb = mean_absolute_error(y_test, y_pred_xgb)
    mse_xgb = mean_squared_error(y_test, y_pred_xgb)
    rmse_xgb = np.sqrt(mse_xgb)
    r2_xgb = r2_score(y_test, y_pred_xgb)
    
    print("\nXGBoost Model Performance:")
    print(f"MAE: ${mae_xgb:.2f}")
    print(f"RMSE: ${rmse_xgb:.2f}")
    print(f"R² Score: {r2_xgb:.4f}")
    
    # Train Random Forest model for comparison
    print("\nTraining Random Forest Model...")
    rf_model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    
    rf_model.fit(X_train_scaled, y_train)
    y_pred_rf = rf_model.predict(X_test_scaled)
    
    # Calculate metrics
    mae_rf = mean_absolute_error(y_test, y_pred_rf)
    mse_rf = mean_squared_error(y_test, y_pred_rf)
    rmse_rf = np.sqrt(mse_rf)
    r2_rf = r2_score(y_test, y_pred_rf)
    
    print("\nRandom Forest Model Performance:")
    print(f"MAE: ${mae_rf:.2f}")
    print(f"RMSE: ${rmse_rf:.2f}")
    print(f"R² Score: {r2_rf:.4f}")
    
    # Select best model
    best_model = xgb_model if r2_xgb > r2_rf else rf_model
    best_model_name = 'XGBoost' if r2_xgb > r2_rf else 'Random Forest'
    print(f"\nBest Model: {best_model_name}")
    
    # Generate forecast
    print("\nGenerating sales forecast...")
    
    def generate_forecast(model, scaler, last_date, periods=90):
        """Generate sales forecast for the next 'periods' days"""
        future_dates = pd.date_range(start=last_date + timedelta(days=1), periods=periods, freq='D')
        future_features = []
        
        for date in future_dates:
            year = date.year
            month = date.month
            quarter = date.quarter
            day_of_week = date.dayofweek
            day_of_month = date.day
            week_of_year = date.isocalendar().week
            
            season = get_season(month)
            season_encoded = le_season.transform([season])[0]
            is_holiday = is_holiday_season(month, day_of_month)
            
            avg_quantity = df['Quantity'].mean()
            avg_discount = df['Discount'].mean()
            
            feature_row = [
                year, month, quarter, day_of_week, day_of_month, week_of_year,
                1, 1, 1, season_encoded,  # Using mode values for encoded features
                is_holiday, avg_quantity, avg_discount
            ]
            
            future_features.append(feature_row)
        
        future_df = pd.DataFrame(future_features, columns=feature_columns)
        future_scaled = scaler.transform(future_df)
        predictions = model.predict(future_scaled)
        
        return future_dates, predictions
    
    # Generate 90-day forecast
    last_date = df['Order Date'].max()
    future_dates, future_predictions = generate_forecast(best_model, scaler, last_date, 90)
    
    # Create forecast dataframe
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Predicted_Sales': future_predictions
    })
    
    print(f"Forecast period: {future_dates[0].strftime('%Y-%m-%d')} to {future_dates[-1].strftime('%Y-%m-%d')}")
    print(f"Total predicted sales: ${future_predictions.sum():,.2f}")
    print(f"Average daily sales: ${future_predictions.mean():.2f}")
    
    # Business insights
    print("\nBUSINESS INSIGHTS & RECOMMENDATIONS")
    print("=" * 50)
    
    # Financial performance
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    profit_margin = (total_profit / total_sales) * 100
    
    print(f"\nFINANCIAL PERFORMANCE:")
    print(f"Total Sales: ${total_sales:,.2f}")
    print(f"Total Profit: ${total_profit:,.2f}")
    print(f"Overall Profit Margin: {profit_margin:.2f}%")
    
    # Top performing categories
    category_performance = df.groupby('Category').agg({
        'Sales': 'sum',
        'Profit': 'sum'
    }).round(2)
    category_performance['Profit_Margin'] = (category_performance['Profit'] / category_performance['Sales'] * 100).round(2)
    category_performance = category_performance.sort_values('Sales', ascending=False)
    
    print(f"\nTOP PERFORMING CATEGORIES:")
    for category, row in category_performance.iterrows():
        print(f"{category}: ${row['Sales']:,.0f} sales, {row['Profit_Margin']:.1f}% margin")
    
    # Regional analysis
    regional_performance = df.groupby('Region').agg({
        'Sales': 'sum',
        'Profit': 'sum'
    }).round(2)
    regional_performance['Profit_Margin'] = (regional_performance['Profit'] / regional_performance['Sales'] * 100).round(2)
    regional_performance = regional_performance.sort_values('Sales', ascending=False)
    
    print(f"\nREGIONAL PERFORMANCE:")
    for region, row in regional_performance.iterrows():
        print(f"{region}: ${row['Sales']:,.0f} sales, {row['Profit_Margin']:.1f}% margin")
    
    # Forecast insights
    forecast_total = future_predictions.sum()
    forecast_avg = future_predictions.mean()
    recent_avg = df['Sales'].mean()
    growth_rate = ((forecast_avg - recent_avg) / recent_avg) * 100
    
    print(f"\nFORECAST INSIGHTS:")
    print(f"Next 90 days predicted sales: ${forecast_total:,.2f}")
    print(f"Average daily sales forecast: ${forecast_avg:.2f}")
    print(f"Current average sales: ${recent_avg:.2f}")
    print(f"Predicted growth rate: {growth_rate:.1f}%")
    
    # Export data for Power BI
    print("\nExporting data for Power BI Dashboard...")
    
    # Historical sales data
    historical_for_powerbi = df[['Order Date', 'Sales', 'Profit', 'Quantity', 'Category', 'Sub-Category', 
                               'Region', 'Segment', 'Year', 'Month', 'Quarter', 'Season', 'IsHolidaySeason']].copy()
    historical_for_powerbi.to_csv('historical_sales_data.csv', index=False)
    
    # Forecast data
    forecast_for_powerbi = forecast_df.copy()
    forecast_for_powerbi['Type'] = 'Forecast'
    forecast_for_powerbi.to_csv('sales_forecast.csv', index=False)
    
    # Category performance summary
    category_summary = df.groupby(['Category', 'Sub-Category']).agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Quantity': 'sum',
        'Order ID': 'count'
    }).reset_index()
    category_summary.columns = ['Category', 'Sub-Category', 'Total_Sales', 'Total_Profit', 'Total_Quantity', 'Order_Count']
    category_summary['Profit_Margin'] = (category_summary['Total_Profit'] / category_summary['Total_Sales'] * 100).round(2)
    category_summary.to_csv('category_performance.csv', index=False)
    
    # Regional performance summary
    regional_summary = df.groupby(['Region', 'State']).agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'count'
    }).reset_index()
    regional_summary.columns = ['Region', 'State', 'Total_Sales', 'Total_Profit', 'Order_Count']
    regional_summary['Profit_Margin'] = (regional_summary['Total_Profit'] / regional_summary['Total_Sales'] * 100).round(2)
    regional_summary.to_csv('regional_performance.csv', index=False)
    
    # Monthly trends
    monthly_trends = df.groupby(['Year', 'Month']).agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'count'
    }).reset_index()
    monthly_trends['Date'] = pd.to_datetime(monthly_trends[['Year', 'Month']].assign(day=1))
    monthly_trends = monthly_trends[['Date', 'Sales', 'Profit', 'Order ID']]
    monthly_trends.columns = ['Date', 'Monthly_Sales', 'Monthly_Profit', 'Order_Count']
    monthly_trends.to_csv('monthly_trends.csv', index=False)
    
    # Model performance metrics
    model_metrics = pd.DataFrame({
        'Metric': ['MAE', 'RMSE', 'R² Score'],
        'XGBoost': [mae_xgb, rmse_xgb, r2_xgb],
        'Random_Forest': [mae_rf, rmse_rf, r2_rf]
    })
    model_metrics.to_csv('model_performance.csv', index=False)
    
    print("Data exported successfully for Power BI!")
    print("\nFiles created:")
    print("  - historical_sales_data.csv")
    print("  - sales_forecast.csv")
    print("  - category_performance.csv")
    print("  - regional_performance.csv")
    print("  - monthly_trends.csv")
    print("  - model_performance.csv")
    
    print("\nSTRATEGIC RECOMMENDATIONS:")
    print("1. FOCUS ON HIGH-MARGIN CATEGORIES:")
    best_margin_category = category_performance.loc[category_performance['Profit_Margin'].idxmax()]
    print(f"   - {category_performance['Profit_Margin'].idxmax()} has the highest margin ({best_margin_category['Profit_Margin']:.1f}%)")
    
    print("\n2. REGIONAL EXPANSION OPPORTUNITIES:")
    best_region = regional_performance.loc[regional_performance['Sales'].idxmax()]
    print(f"   - {regional_performance['Sales'].idxmax()} is your top-performing region")
    
    print("\n3. INVENTORY MANAGEMENT:")
    if growth_rate > 0:
        print(f"   - Prepare for {growth_rate:.1f}% growth in sales")
        print("   - Increase inventory levels accordingly")
    else:
        print(f"   - Sales may decline by {abs(growth_rate):.1f}%")
        print("   - Focus on cost optimization and efficiency")
    
    print("\n4. MARKETING FOCUS:")
    print("   - Target high-value customer segments")
    print("   - Optimize pricing strategies for low-margin products")
    print("   - Leverage seasonal trends for promotional campaigns")
    
    print("\nAnalysis Complete! Check the generated CSV files for Power BI dashboard creation.")
    print("=" * 60)

if __name__ == "__main__":
    main()
