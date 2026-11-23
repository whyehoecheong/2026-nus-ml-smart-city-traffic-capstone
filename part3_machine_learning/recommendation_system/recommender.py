import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

def recommend_travel_window(dfp, day_type, weather_condition):
    logger.info("Initializing temporal traveler recommendations...")
    df_rec = dfp.copy()
    df_rec['Day_Type'] = df_rec['day_of_week'].apply(lambda d: 'Weekend' if d >= 5 else 'Weekday')

    filtered_df = df_rec[
        (df_rec['Day_Type'] == day_type) &
        (df_rec['weather_main'] == weather_condition)
    ]

    if len(filtered_df) < 50:
        logger.warning(f"Small sample size ({len(filtered_df)}) for '{weather_condition}'. Falling back to overall '{day_type}' profile.")
        filtered_df = df_rec[df_rec['Day_Type'] == day_type]
        weather_note = f" (Note: Displaying fallback default weather because '{weather_condition}' sample size is too small)"
    else:
        logger.info(f"Successfully filtered {len(filtered_df)} journeys matching travel parameters.")
        weather_note = ""

    hourly_avg = filtered_df.groupby('hour')['traffic_volume'].mean().reset_index()
    active_hours = hourly_avg[(hourly_avg['hour'] >= 7) & (hourly_avg['hour'] <= 20)]
    best_hours = active_hours.sort_values(by='traffic_volume').head(3)

    optimal_hour = int(best_hours.iloc[0]['hour'])
    optimal_vol = int(best_hours.iloc[0]['traffic_volume'])

    start_time_str = f"{optimal_hour:02d}:00"
    end_time_str = f"{(optimal_hour + 1):02d}:00"

    print(f"=== Dynamic Travel Timing Optimizer ===")
    print(f"Target Journey context: {day_type} under {weather_condition} conditions.{weather_note}\n")
    print(f'"For a {day_type.lower()} journey during {weather_condition.lower()} weather, consider travelling between {start_time_str} and {end_time_str}, when historical traffic volume averages just {optimal_vol} vehicles."\n')

    print("Top 3 Recommended Daytime Windows:")
    for i, row in best_hours.iterrows():
        h = int(row['hour'])
        print(f"  * {h:02d}:00 - {(h+1):02d}:00 (Avg. Volume: {int(row['traffic_volume'])} vehicles)")

    logger.info("Recommendation extraction process complete.")
