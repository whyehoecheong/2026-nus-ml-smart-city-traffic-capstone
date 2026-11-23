import numpy as np
import pandas as pd
import joblib
import logging
from scipy.stats import ks_2samp
from sklearn.metrics import mean_squared_error

logger = logging.getLogger(__name__)

def run_drift_analysis(baseline_df, live_df, baseline_y, live_actuals, model, scaler, features_list):
    logger.info("Starting production data validation and drift metrics scan...")
    ks_stat, p_val = ks_2samp(baseline_df['temp'], live_df['temp'])
    temp_drift = bool(p_val < 0.05)
    if temp_drift:
        logger.warning(f"🚨 ALERT: Statistically significant environment shift detected in Temperature! p-value: {p_val:.4e}")
    else:
        logger.info("Temperature environmental feature remains stable.")

    scaled_inputs = scaler.transform(live_df[features_list])
    predictions = model.predict(scaled_inputs)
    live_mse = mean_squared_error(live_actuals, predictions)

    baseline_preds = model.predict(scaler.transform(baseline_df[features_list]))
    baseline_mse = mean_squared_error(baseline_y, baseline_preds)
    warning_threshold = baseline_mse * 1.5

    performance_degraded = bool(live_mse > warning_threshold)
    if performance_degraded:
        logger.warning(f"🚨 ALERT: Model accuracy degradation detected! Live MSE: {live_mse:.2f} vs Threshold: {warning_threshold:.2f}")
    else:
        logger.info("Live model prediction accuracy is within safe operational thresholds.")

    return temp_drift, performance_degraded, ks_stat, p_val, live_mse, warning_threshold
