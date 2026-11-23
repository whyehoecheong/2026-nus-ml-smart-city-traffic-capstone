import os
import logging
import pandas as pd
import numpy as np

# Configure a logger specific to this module
logger = logging.getLogger(__name__)

# Define explicit severity order for weather_main to handle Defect L1 hourly collapse
WEATHER_SEVERITY = [
    'Thunderstorm', 'Squall', 'Tornado', 'Snow', 'Rain', 'Drizzle',
    'Mist', 'Smoke', 'Haze', 'Fog', 'Clouds', 'Clear'
]
WEATHER_SEVERITY_MAP = {weather: i for i, weather in enumerate(WEATHER_SEVERITY)}

def load_data(file_path):
    """Task 1.1: Load raw CSV using file handling and appropriate try-except handling"""
    if not os.path.exists(file_path):
        logger.error(f"File not found at path: {file_path}")
        raise FileNotFoundError(f"Target CSV file '{file_path}' does not exist.")

    try:
        df = pd.read_csv(file_path)
        logger.info(f"Successfully loaded raw CSV file. Rows: {df.shape[0]}, Columns: {df.shape[1]}")
        return df
    except FileNotFoundError as e:
        logger.error(f"File not found exception: {e}", exc_info=True)
        raise
    except pd.errors.ParserError as e:
        logger.error(f"Parsing error encountered while reading CSV: {e}", exc_info=True)
        raise
    except Exception as e:
        logger.error(f"Unexpected error occurred during file reading: {e}", exc_info=True)
        raise

def validate_schema(df):
    """Task 1.2: Validate dataset schema before other operations"""
    expected_columns = {
        'holiday', 'temp', 'rain_1h', 'snow_1h', 'clouds_all',
        'weather_main', 'weather_description', 'date_time', 'traffic_volume'
    }
    current_columns = set(df.columns)
    missing_columns = expected_columns - current_columns

    if missing_columns:
        error_msg = f"Schema validation failed. Missing columns: {missing_columns}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    logger.info("Schema validation passed. All expected columns are present.")

def clean_data(df):
    """Task 1.3 & 1.4: Perform step-by-step cleaning, profiling, and group-by median imputation"""
    df_cleaned = df.copy()

    # Step 1: Remove duplicate rows (Recoverable event -> WARNING)
    initial_rows = len(df_cleaned)
    df_cleaned = df_cleaned.drop_duplicates()
    dropped_duplicates = initial_rows - len(df_cleaned)
    if dropped_duplicates > 0:
        logger.warning(f"Removed {dropped_duplicates} duplicate rows based on identical row values.")
    logger.info("Completed duplicate row removal check.")

    # Step 2: Parse and validate date/time fields
    try:
        df_cleaned['date_time'] = pd.to_datetime(df_cleaned['date_time'])
        logger.info("Successfully parsed 'date_time' to datetime objects.")
    except Exception as e:
        logger.error(f"Error parsing 'date_time' column: {e}", exc_info=True)
        raise

    # Step 3: Standardise categorical values
    if 'weather_main' in df_cleaned.columns:
        original_unique = df_cleaned['weather_main'].nunique()
        df_cleaned['weather_main'] = df_cleaned['weather_main'].astype(str).str.strip().str.title()
        new_unique = df_cleaned['weather_main'].nunique()
        if original_unique != new_unique:
            logger.warning(f"Standardised 'weather_main' categories. Unique count changed from {original_unique} to {new_unique}.")
        logger.info("Categorical standardization completed.")

    # Collapse Repeating Timestamps to Hourly Grain (Defect L1)
    logger.info("Starting hourly collapse to handle repeating timestamps...")
    df_cleaned['severity_rank'] = df_cleaned['weather_main'].map(WEATHER_SEVERITY_MAP).fillna(len(WEATHER_SEVERITY))
    df_cleaned = df_cleaned.sort_values(by=['date_time', 'severity_rank'])
    df_cleaned = df_cleaned.drop_duplicates(subset=['date_time'], keep='first').drop(columns=['severity_rank'])

    assert df_cleaned['date_time'].is_unique, "Data grain corruption: date_time index is not unique after collapse!"
    logger.info(f"Hourly collapse complete. Unique timestamps: {len(df_cleaned)}")

    # Forward-Fill holiday Across Calendar Dates (Defect L4)
    holiday_before = (df_cleaned['holiday'] != 'None').sum()
    full_idx = pd.date_range(start=df_cleaned['date_time'].min(), end=df_cleaned['date_time'].max(), freq='h')
    df_temp = df_cleaned.set_index('date_time').reindex(full_idx)
    df_temp['holiday'] = df_temp['holiday'].replace('None', np.nan)
    df_temp['holiday'] = df_temp['holiday'].ffill(limit=23)
    df_temp['holiday'] = df_temp['holiday'].fillna('None')
    df_cleaned = df_temp.reindex(df_cleaned['date_time']).reset_index().rename(columns={'index': 'date_time'})
    holiday_after = (df_cleaned['holiday'] != 'None').sum()
    logger.warning(f"Forward-filled holiday counts: changed from {holiday_before} to {holiday_after} holiday hours.")

    # Step 4: Handle Outliers/Impossible values
    df_cleaned['month'] = df_cleaned['date_time'].dt.month
    impossible_temp_mask = df_cleaned['temp'] == 0
    affected_temp_rows = impossible_temp_mask.sum()
    if affected_temp_rows > 0:
        logger.warning(f"Detected {affected_temp_rows} rows with an impossible temperature of 0 Kelvin. Initiating monthly median imputation.")
        for month in sorted(df_cleaned['month'].dropna().unique()):
            month_mask = df_cleaned['month'] == month
            valid_month_median = df_cleaned.loc[month_mask & (~impossible_temp_mask), 'temp'].median()
            df_cleaned.loc[month_mask & impossible_temp_mask, 'temp'] = valid_month_median
        logger.info("Imputed temperature outliers utilizing monthly median values.")

    extreme_rain_mask = df_cleaned['rain_1h'] > 9000
    affected_rain_rows = extreme_rain_mask.sum()
    if affected_rain_rows > 0:
        logger.warning(f"Detected {affected_rain_rows} rows with physically implausible rainfall (>9000mm). Initiating monthly median imputation.")
        for month in sorted(df_cleaned['month'].dropna().unique()):
            month_mask = df_cleaned['month'] == month
            valid_rain_median = df_cleaned.loc[month_mask & (~extreme_rain_mask), 'rain_1h'].median()
            df_cleaned.loc[month_mask & extreme_rain_mask, 'rain_1h'] = valid_rain_median
        logger.info("Imputed extreme rainfall outliers utilizing monthly median values.")

    dropout_mask = df_cleaned['traffic_volume'] == 0
    affected_dropout_rows = dropout_mask.sum()
    if affected_dropout_rows > 0:
        logger.warning(f"Detected {affected_dropout_rows} rows with traffic volume dropouts (0). Initiating monthly median imputation.")
        for month in sorted(df_cleaned['month'].dropna().unique()):
            month_mask = df_cleaned['month'] == month
            valid_traffic_median = df_cleaned.loc[month_mask & (~dropout_mask), 'traffic_volume'].median()
            df_cleaned.loc[month_mask & dropout_mask, 'traffic_volume'] = valid_traffic_median
        logger.info("Imputed zero-traffic volume dropouts utilizing monthly median values.")

    df_cleaned = df_cleaned.drop(columns=['month'])
    return df_cleaned

def run_pipeline(file_path):
    try:
        logger.info("Starting the data pipeline execution...")
        df = load_data(file_path)
        validate_schema(df)
        cleaned_df = clean_data(df)

        out_path = 'data/processed/traffic_clean.csv'
        cleaned_df.to_csv(out_path, index=False)
        logger.info(f"Saved single-source-of-truth clean dataset to {out_path}")

        logger.info("Pipeline executed successfully!")
        return cleaned_df
    except Exception as e:
        logger.error("Pipeline failed to complete execution.", exc_info=True)
        return None
