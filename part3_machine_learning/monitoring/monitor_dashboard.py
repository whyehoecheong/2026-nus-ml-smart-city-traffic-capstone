import numpy as np
import pandas as pd
import joblib
from scipy.stats import ks_2samp
from sklearn.metrics import mean_squared_error
import gradio as gr

def run_drift_analysis(baseline_df, live_df, baseline_y, live_actuals, model, scaler, features_list):
    # 1. Feature Drift K-S Test
    ks_stat, p_val = ks_2samp(baseline_df['temp'], live_df['temp'])
    temp_drift = bool(p_val < 0.05)
    
    # 2. Accuracy Drift MSE Check
    scaled_inputs = scaler.transform(live_df[features_list])
    predictions = model.predict(scaled_inputs)
    live_mse = mean_squared_error(live_actuals, predictions)
    
    # Establish baseline threshold
    baseline_preds = model.predict(scaler.transform(baseline_df[features_list]))
    baseline_mse = mean_squared_error(baseline_y, baseline_preds)
    warning_threshold = baseline_mse * 1.5
    
    performance_degraded = bool(live_mse > warning_threshold)
    return temp_drift, performance_degraded, ks_stat, p_val, live_mse, warning_threshold

# Code to launch the web dashboard
def get_system_status(temperature_shift, performance_degraded):
    is_alert = temperature_shift or performance_degraded
    if not is_alert:
        status_html = """
        <div style='background-color: #d4edda; color: #155724; padding: 20px; border-radius: 8px; text-align: center; border: 2px solid #c3e6cb;'>
            <h1 style='margin: 0; font-size: 28px;'>🟢 SYSTEM STATUS: PASS</h1>
            <p style='margin: 5px 0 0 0; font-size: 16px;'>All production metrics are within normal operational limits.</p>
        </div>
        """
    else:
        status_html = """
        <div style='background-color: #f8d7da; color: #721c24; padding: 20px; border-radius: 8px; text-align: center; border: 2px solid #f5c6cb;'>
            <h1 style='margin: 0; font-size: 28px;'>🚨 SYSTEM STATUS: ALERT</h1>
            <p style='margin: 5px 0 0 0; font-size: 16px;'>Requires immediate investigation by the MLOps engineering team.</p>
        </div>
        """
        
    feature_status = "❌ DRIFT DETECTED" if temperature_shift else "✅ STABLE"
    accuracy_status = "❌ DEGRADED" if performance_degraded else "✅ NORMAL"
    
    checklist_html = f"""
    <table style='width: 100%; border-collapse: collapse; margin-top: 15px;'>
        <tr style='background-color: #f2f2f2; border-bottom: 1px solid #ddd;'>
            <th style='padding: 10px; text-align: left;'>Monitoring Target</th>
            <th style='padding: 10px; text-align: left;'>Status</th>
        </tr>
        <tr style='border-bottom: 1px solid #ddd;'>
            <td style='padding: 10px;'>Feature Distribution (Temperature Drift)</td>
            <td style='padding: 10px; font-weight: bold;'>{feature_status}</td>
        </tr>
        <tr>
            <td style='padding: 10px;'>Model Output Error (MSE Degradation)</td>
            <td style='padding: 10px; font-weight: bold;'>{accuracy_status}</td>
        </tr>
    </table>
    """
    return status_html, checklist_html

if __name__ == '__main__':
    print("Monitoring suite ready to be imported or run within production pipelines.")
