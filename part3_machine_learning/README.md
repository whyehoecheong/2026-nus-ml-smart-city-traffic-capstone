Interstate Traffic Volume Modeling & MLOps Pipeline
This project implements an end-to-end Machine Learning operations (MLOps) pipeline for traffic forecasting, risk prediction, travel recommendation, and production model monitoring using the Metro Interstate Traffic Volume dataset.

📊 Data & Proxy Target Clarification
Accident Dataset Status: This project uses a documented proxy for accident risk rather than a real, raw accident record dataset.
Proxy Logic: The proxy variable high_risk was engineered based on:
Highly congested traffic conditions (traffic volume in the upper quantiles: High or Severe).
Severe or low-visibility environmental conditions (Thunderstorm, Snow, Squall, Tornado, Mist, Rain, Fog, Haze, Drizzle, Smoke).
📂 Project Structure
├── Metro_Interstate_Traffic_Volume.csv  # Dataset containing hourly volume & weather
├── rf_accident_risk_classifier.joblib   # Serialized classification model artifact
├── rf_traffic_volume_regressor.joblib   # Serialized regression model artifact
├── feature_scaler.joblib                # Scaler utilized for feature standardization
├── mlflow.db                            # SQLite database housing MLflow run metadata
├── mlruns/                              # Local directory holding logged MLflow binaries
│
├── recommendation_system/               # Temporal Optimizer Module
│   └── recommender.py                   # Dynamic travel window recommending functions
│
└── Monitoring/                          # Production Monitoring Module
    └── monitor_dashboard.py             # Feature Drift, Accuracy Drift, and Gradio Panel
🚀 Execution & Setup Instructions
1. Prerequisites & Package Installation
Install the required third-party libraries for the application:

pip install pandas numpy scikit-learn joblib mlxtend mlflow gradio scipy torch
2. Running Experiment Tracking (MLflow)
To verify model tracking parameters, metrics, and models locally in SQLite:

# Check the sqlite tracking runs
mlflow ui --backend-store-uri sqlite:///mlflow.db
3. Executing the Travel Timing Recommender
To run the recommendation module, import and execute the recommender function inside python:

from recommendation_system.recommender import recommend_travel_window
import pandas as pd

dfp = pd.read_csv('Metro_Interstate_Traffic_Volume.csv')
recommend_travel_window(dfp, day_type='Weekday', weather_condition='Rain')
4. Running the Production Monitoring & Alerting Dashboard
Launch the interactive Gradio monitoring panel locally to simulate and test feature drift (Kolmogorov-Smirnov Test) and prediction error drift (MSE degradation warnings):

python Monitoring/monitor_dashboard.py