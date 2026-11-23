import numpy as np
import pandas as pd
import logging
import config

# Configure module-level logger
logger = logging.getLogger(__name__)

def engineering_features(df, debug_mode=False):
    """
    Performs Feature Engineering on the cleaned dataset.
    """
    logger.info(f"Shape of dataset BEFORE feature engineering: {df.shape[0]} rows, {df.shape[1]} columns.")

    df_feat = df.copy()

    # Ensure date_time is parsed
    df_feat['date_time'] = pd.to_datetime(df_feat['date_time'])
    df_feat['hour'] = df_feat['date_time'].dt.hour
    df_feat['day_of_week'] = df_feat['date_time'].dt.dayofweek
    df_feat['is_weekend'] = df_feat['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)

    # Cyclical Encoding (Hour: 24.0 period, Weekday: 7.0 period)
    df_feat['hour_sin'] = np.sin(2 * np.pi * df_feat['hour'] / 24.0)
    df_feat['hour_cos'] = np.cos(2 * np.pi * df_feat['hour'] / 24.0)
    df_feat['day_of_week_sin'] = np.sin(2 * np.pi * df_feat['day_of_week'] / 7.0)
    df_feat['day_of_week_cos'] = np.cos(2 * np.pi * df_feat['day_of_week'] / 7.0)

    # Derive Severe Weather and Low Visibility Indicators
    if 'weather_main' in df_feat.columns:
        df_feat['is_severe_weather'] = df_feat['weather_main'].apply(
            lambda x: 1 if str(x).strip().title() in config.SEVERE_WEATHER_PROXIES else 0
        )
        df_feat['is_low_visibility'] = df_feat['weather_main'].apply(
            lambda x: 1 if str(x).strip().title() in config.LOW_VISIBILITY_PROXIES else 0
        )
    else:
        df_feat['is_severe_weather'] = 0
        df_feat['is_low_visibility'] = 0

    # One-hot encoding of Weather Categories
    if 'weather_main' in df_feat.columns:
        weather_dummies = pd.get_dummies(df_feat['weather_main'], prefix='weather', dtype=int)
        df_feat = pd.concat([df_feat, weather_dummies], axis=1)

    df_feat['is_freezing'] = (df_feat['temp'] < 273.15).astype(int)

    # Min-Max Scaling
    for col in ['temp', 'rain_1h']:
        if col in df_feat.columns:
            min_val = df_feat[col].min()
            max_val = df_feat[col].max()
            if max_val != min_val:
                df_feat[f'{col}_scaled'] = (df_feat[col] - min_val) / (max_val - min_val)
            else:
                df_feat[f'{col}_scaled'] = 0.0

    # Quartile-based Congestion Binning with distinct, clear naming (quartile_congestion_tier)
    if 'traffic_volume' in df_feat.columns:
        q25 = df_feat['traffic_volume'].quantile(0.25)
        q50 = df_feat['traffic_volume'].quantile(0.50)
        q75 = df_feat['traffic_volume'].quantile(0.75)

        if debug_mode:
            logger.debug(f"Calculated Quartile Thresholds for Congestion: Q25={q25}, Q50={q50}, Q75={q75}")

        conditions = [
            (df_feat['traffic_volume'] <= q25),
            (df_feat['traffic_volume'] > q25) & (df_feat['traffic_volume'] <= q50),
            (df_feat['traffic_volume'] > q50) & (df_feat['traffic_volume'] <= q75),
            (df_feat['traffic_volume'] > q75)
        ]
        choices = ['Quartile-Low', 'Quartile-Medium-Low', 'Quartile-Medium-High', 'Quartile-High']
        df_feat['quartile_congestion_tier'] = np.select(conditions, choices, default='Unknown')
        # Maintain legacy column alias if downstream visualization depends on it
        df_feat['congestion_category'] = df_feat['quartile_congestion_tier']

    logger.info(f"Shape of dataset AFTER feature engineering: {df_feat.shape[0]} rows, {df_feat.shape[1]} columns.")

    return df_feat
