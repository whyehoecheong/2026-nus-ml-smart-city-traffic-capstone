import pandas as pd
import numpy as np
import logging
import argparse
import sys

# Configure a logger for this file, but actual setup of dual handlers is done in main() entry point
logger = logging.getLogger("TrafficApp")

class TrafficAnalyticsApp:
    def __init__(self, data_path_or_df):
        if isinstance(data_path_or_df, str):
            self.df = pd.read_csv(data_path_or_df)
        else: 
            self.df = data_path_or_df.copy()

        self.df['date_time'] = pd.to_datetime(self.df['date_time'])
        self.df = self.df.set_index('date_time').sort_index()

    def query_datetime(self, datetime_str):
        """Query traffic for a specific date and hour."""
        logger.info(f"Command Invoked: query-datetime | Arguments: datetime_str='{datetime_str}'")
        try:
            target_dt = pd.to_datetime(datetime_str)
        except Exception:
            logger.error(f"Invalid input for datetime: '{datetime_str}'. Format must be YYYY-MM-DD HH:MM:SS.")
            return

        if target_dt in self.df.index:
            row = self.df.loc[target_dt]
            if isinstance(row, pd.DataFrame):
                row = row.iloc[0]
            print(f"\n--- Query Results for {target_dt} ---")
            print(f"Traffic Volume: {row.get('traffic_volume', 'N/A')}")
            print(f"Congestion Category: {row.get('congestion_category', 'N/A')}")
            print(f"Weather: {row.get('weather_main', 'N/A')} ({row.get('weather_description', 'N/A')})")
            print(f"Temperature: {row.get('temp', 'N/A')} K")
        else:
            closest_matches = self.df.index[self.df.index.indexer_between_time(target_dt.time(), target_dt.time())]
            day_matches = closest_matches[closest_matches.date == target_dt.date()]
            if len(day_matches) > 0:
                row = self.df.loc[day_matches[0]]
                print(f"\n--- Nearest Query Results for {day_matches[0]} ---")
                print(f"Traffic Volume: {row.get('traffic_volume', 'N/A')}")
                print(f"Congestion Category: {row.get('congestion_category', 'N/A')}")
            else:
                print(f"\nNo exact traffic records found for '{target_dt}'.")

    def high_traffic_periods(self, threshold):
        """Retrieve hours exceeding the specified traffic volume threshold."""
        # Validate/convert first before doing logging or filtering (Validation Order Requirement)
        try:
            valid_threshold = int(threshold)
        except (ValueError, TypeError):
            logger.error(f"Invalid threshold argument: '{threshold}'. Must be an integer.")
            return

        logger.info(f"Command Invoked: high-traffic | Arguments: threshold={valid_threshold}")

        high_traffic_df = self.df[self.df['traffic_volume'] >= valid_threshold]
        print(f"\n--- High Traffic Periods (Volume >= {valid_threshold}) ---")
        print(f"Total hours matching: {len(high_traffic_df)} / {len(self.df)}")
        if len(high_traffic_df) > 0:
            print(high_traffic_df[['traffic_volume', 'congestion_category', 'weather_main']].head(10))

    def recommend_travel_periods(self, day_of_week):
        """Identify hourly windows recommended for travel (Low/Medium-Low congestion)."""
        logger.info(f"Command Invoked: recommend-travel | Arguments: day_of_week={day_of_week}")
        try:
            day_num = int(day_of_week)
            if day_num < 0 or day_num > 6:
                raise ValueError
        except ValueError:
            logger.error(f"Invalid day_of_week: '{day_of_week}'. Must be an integer between 0 (Monday) and 6 (Sunday).")
            return

        day_df = self.df[self.df.index.dayofweek == day_num]
        if day_df.empty:
            print(f"No matching data for weekday index: {day_num}")
            return

        hourly_stats = day_df.groupby(day_df.index.hour).agg(
            avg_volume=('traffic_volume', 'mean'),
            low_congestion_ratio=('congestion_category', lambda x: np.mean(x.isin(['Quartile-Low', 'Quartile-Medium-Low'])))
        )

        recommendations = hourly_stats.sort_values(by='low_congestion_ratio', ascending=False).head(3)

        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        print(f"\n--- Travel Recommendations for {days[day_num]} ---")
        print("Top 3 hours with lightest predicted traffic:")
        for hour, data in recommendations.iterrows():
            print(f"- Hour {hour:02d}:00 (Avg Volume: {int(data['avg_volume'])}, Light Traffic Probability: {data['low_congestion_ratio']*100:.1f}%)")

    def compare_weekday_weekend(self):
        """Compare average traffic volumes between weekday and weekend hours."""
        logger.info("Command Invoked: compare-weekend | Arguments: None")
        
        self.df['is_weekend'] = self.df.index.dayofweek.map(lambda x: 1 if x >= 5 else 0)
        avg_volumes = self.df.groupby('is_weekend')['traffic_volume'].mean()
        
        weekday_avg = avg_volumes.get(0, np.nan)
        weekend_avg = avg_volumes.get(1, np.nan)
        
        print(f"\n--- Weekday vs. Weekend Hourly Traffic Comparison ---")
        print(f"Weekday Average Hourly Volume: {weekday_avg:.2f} vehicles")
        print(f"Weekend Average Hourly Volume: {weekend_avg:.2f} vehicles")
        if not np.isnan(weekday_avg) and not np.isnan(weekend_avg):
            diff = weekday_avg - weekend_avg
            pct = (diff / weekday_avg) * 100
            direction = "busier" if diff > 0 else "quieter"
            print(f"Analysis: Weekdays are on average {abs(pct):.1f}% {direction} than weekends.")


def setup_main_logging():
    """Configure dual-stream logging: print INFO+ to console, append detailed DEBUG to file."""
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)

    if root_logger.hasHandlers():
        root_logger.handlers.clear()

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Stream Handler (Stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # File Handler (Preserve committed logs via append mode)
    file_handler = logging.FileHandler('pipeline.log', mode='a')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)


def main():
    setup_main_logging()

    parser = argparse.ArgumentParser(description="Mini Traffic Analytics Command-Line Application")
    parser.add_argument('--data', type=str, default='data/processed/traffic_clean.csv', help='Path to processed csv data')
    subparsers = parser.add_subparsers(dest='command', help='Commands available')

    p_query = subparsers.add_parser('query-datetime', help='Query traffic details for a target timestamp')
    p_query.add_argument('datetime_str', type=str, help='Timestamp in "YYYY-MM-DD HH:MM:SS" format')

    p_high = subparsers.add_parser('high-traffic', help='List hours exceeding a specific traffic volume limit')
    p_high.add_argument('--threshold', type=str, default='5000', help='Integer threshold limit')

    p_rec = subparsers.add_parser('recommend-travel', help='Get optimal travel hours on a weekday')
    p_rec.add_argument('day_of_week', type=str, help='Integer weekday from 0 (Mon) to 6 (Sun)')

    p_comp = subparsers.add_parser('compare-weekend', help='Compare average traffic volumes between weekday and weekend')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    try:
        app = TrafficAnalyticsApp(args.data)
        if args.command == 'query-datetime':
            app.query_datetime(args.datetime_str)
        elif args.command == 'high-traffic':
            app.high_traffic_periods(args.threshold)
        elif args.command == 'recommend-travel':
            app.recommend_travel_periods(args.day_of_week)
        elif args.command == 'compare-weekend':
            app.compare_weekday_weekend()
    except Exception as e: 
        logger.critical(f"Application failed to start: {e}", exc_info=True)

if __name__ == '__main__':
    main()
