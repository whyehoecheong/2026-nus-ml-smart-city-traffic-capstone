-- Part 1 Task 1.1
DELETE FROM Metro_Interstate_Traffic_Volume
WHERE rowid NOT IN (
    SELECT MIN(rowid)
    FROM Metro_Interstate_Traffic_Volume
    GROUP BY date_time
);
	Select count(*) from Metro_Interstate_Traffic_Volume


-- Part 1 Task 1.2 
CREATE VIEW IF NOT EXISTS v_annual_traffic_comparison AS
    WITH yearly_summary AS (
        SELECT 
            substr(field8, 1, 4) AS year,
            SUM(CAST(field9 AS INTEGER)) AS total_traffic_volume
        FROM Metro_Interstate_Traffic_Volume
        WHERE field8 != 'date_time'
          AND substr(field8, 1, 4) BETWEEN '2012' AND '2017'
        GROUP BY year
    )
    SELECT 
        year,
        LAG(total_traffic_volume) OVER (ORDER BY year) AS prev_year_traffic,
        total_traffic_volume AS current_year_traffic,
        total_traffic_volume - LAG(total_traffic_volume) OVER (ORDER BY year) AS volume_difference,
        ROUND(
            (total_traffic_volume - LAG(total_traffic_volume) OVER (ORDER BY year)) * 100.0 / 
            LAG(total_traffic_volume) OVER (ORDER BY year), 
            2
        ) || '%' AS pct_change,
        CASE 
            WHEN LAG(total_traffic_volume) OVER (ORDER BY year) IS NULL THEN 'Baseline'
            WHEN total_traffic_volume > LAG(total_traffic_volume) OVER (ORDER BY year) THEN 'Increase'
            WHEN total_traffic_volume < LAG(total_traffic_volume) OVER (ORDER BY year) THEN 'Decrease'
            ELSE 'No Change'
        END AS trend
    FROM yearly_summary
    ORDER BY year;
    
	
	SELECT * FROM v_annual_traffic_comparison;

	-- part 1 Task 1.2
	WITH yearly_summary AS (
    SELECT 
        substr(date_time, 1, 4) AS year,
        SUM(traffic_volume) AS total_traffic_volume
    FROM Metro_Interstate_Traffic_Volume
    GROUP BY year
)
SELECT 
    year,
    LAG(total_traffic_volume) OVER (ORDER BY year) AS prev_year_traffic,
    total_traffic_volume AS current_year_traffic,
    total_traffic_volume - LAG(total_traffic_volume) OVER (ORDER BY year) AS volume_difference,
    ROUND(
        (total_traffic_volume - LAG(total_traffic_volume) OVER (ORDER BY year)) * 100.0 / 
        LAG(total_traffic_volume) OVER (ORDER BY year), 
        2
    ) || '%' AS pct_change,
    CASE 
        WHEN LAG(total_traffic_volume) OVER (ORDER BY year) IS NULL THEN 'Baseline'
        WHEN total_traffic_volume > LAG(total_traffic_volume) OVER (ORDER BY year) THEN 'Increase'
        WHEN total_traffic_volume < LAG(total_traffic_volume) OVER (ORDER BY year) THEN 'Decrease'
        ELSE 'No Change'
    END AS trend
FROM yearly_summary;
	
	   SELECT 
        date,
        holiday,
        ROUND(AVG(temp_celsius), 1) AS avg_celsius,
        ROUND(AVG(temp_fahrenheit), 1) AS avg_fahrenheit,
        MIN(temp_celsius) AS min_celsius,
        MAX(temp_celsius) AS max_celsius,
        ROUND(AVG(traffic_volume), 0) AS avg_hourly_traffic
    FROM v_temperature_analysis
    WHERE date IN ('2015-01-01', '2015-09-07', '2016-01-01', '2016-09-05', '2017-01-01', '2017-01-02', '2017-09-04')
    GROUP BY date
    ORDER BY date;
	
	-- Part 1 Task 1.3
	WITH holiday_targets AS (
    -- New Year's Day (Jan 1)
    SELECT 'New Year''s Day' AS holiday_type, '2015' AS year, '2015-01-01' AS target_date UNION ALL
    SELECT 'New Year''s Day', '2016', '2016-01-01' UNION ALL
    SELECT 'New Year''s Day', '2017', '2017-01-01' UNION ALL
    
    -- Labor Day (First Monday in September)
    SELECT 'Labor Day', '2015', '2015-09-07' UNION ALL
    SELECT 'Labor Day', '2016', '2016-09-05' UNION ALL
    SELECT 'Labor Day', '2017', '2017-09-04'
),
daily_metrics AS (
    SELECT 
        h.holiday_type,
        h.year,
        h.target_date,
        COUNT(t.temp) AS hours_recorded,
        AVG(t.temp) AS avg_k,
        MIN(t.temp) AS min_k,
        MAX(t.temp) AS max_k,
        MAX(t.temp) - MIN(t.temp) AS range_k,
        -- Population standard deviation of hourly temperatures
        SQRT(AVG(t.temp * t.temp) - (AVG(t.temp) * AVG(t.temp))) AS std_dev_k
    FROM holiday_targets h
    LEFT JOIN Metro_Interstate_Traffic_Volume t
        ON substr(t.date_time, 1, 10) = h.target_date
        AND t.temp > 0  -- Filter out faulty 0K sensor values
    GROUP BY h.holiday_type, h.year, h.target_date
)
SELECT 
    holiday_type,
    year,
    target_date,
    hours_recorded,
    
    -- Average Temperatures
    ROUND(avg_k, 2) AS avg_kelvin,
    ROUND(avg_k - 273.15, 1) || ' °C' AS avg_celsius,
    ROUND((avg_k - 273.15) * 9.0 / 5.0 + 32, 1) || ' °F' AS avg_fahrenheit,
    
    -- Minimum & Maximum
    ROUND(min_k - 273.15, 1) || ' °C' AS min_celsius,
    ROUND(max_k - 273.15, 1) || ' °C' AS max_celsius,
    
    -- Diurnal Range (Max - Min) & Intraday Stability
    ROUND(range_k, 1) || ' °C' AS temp_range,
    ROUND(std_dev_k, 2) AS intraday_std_dev
FROM daily_metrics
ORDER BY holiday_type, year;
	
-- Temperature
WITH holiday_dates AS (
    SELECT '2015 New Year''s Day' AS holiday, '2015-01-01' AS target_date UNION ALL
    SELECT '2015 Labor Day', '2015-09-07' UNION ALL
    SELECT '2016 New Year''s Day', '2016-01-01' UNION ALL
    SELECT '2016 Labor Day', '2016-09-05' UNION ALL
    SELECT '2017 New Year''s Day', '2017-01-01' UNION ALL
    SELECT '2017 New Year''s Observed (Jan 2)', '2017-01-02' UNION ALL
    SELECT '2017 Labor Day', '2017-09-04'
)
SELECT 
    h.holiday,
    h.target_date,
    COUNT(t.temp) AS hours_recorded,
    ROUND(AVG(t.temp), 2) AS avg_kelvin,
    ROUND(AVG(t.temp) - 273.15, 1) || ' °C' AS avg_celsius,
    ROUND((AVG(t.temp) - 273.15) * 9.0 / 5.0 + 32, 1) || ' °F' AS avg_fahrenheit,
    ROUND(MIN(t.temp) - 273.15, 1) || ' °C' AS min_celsius,
    ROUND(MAX(t.temp) - 273.15, 1) || ' °C' AS max_celsius
FROM holiday_dates h
LEFT JOIN Metro_Interstate_Traffic_Volume t 
    ON substr(t.date_time, 1, 10) = h.target_date
GROUP BY h.holiday, h.target_date
ORDER BY h.target_date;
	
	
	-- create temp VIEW
DROP VIEW IF EXISTS v_temperature_analysis;

CREATE VIEW v_temperature_analysis AS
SELECT 
    -- Timestamps and Date Parts
    date_time,
    substr(date_time, 1, 10) AS date,
    substr(date_time, 1, 4)  AS year,
    substr(date_time, 6, 2)  AS month,
    substr(date_time, 9, 2)  AS day,
    CAST(substr(date_time, 12, 2) AS INTEGER) AS hour,
    
    -- Cleaned Holiday ('None' converted to NULL)
    CASE 
        WHEN holiday = 'None' OR holiday IS NULL THEN NULL 
        ELSE holiday 
    END AS holiday,

    -- Temperature
    temp,
    ROUND(temp - 273.15, 2) AS temp_celsius,

    -- Weather Attributes
    rain_1h,
    snow_1h,
    clouds_all,
    weather_main,
    weather_description,

    -- Traffic Volume
    traffic_volume

FROM Metro_Interstate_Traffic_Volume;
	
	-- Holiday temperature VIEW
	DROP VIEW IF EXISTS v_holiday_traffic_temp_comparison;
    
    CREATE VIEW v_holiday_traffic_temp_comparison AS
    WITH holiday_lookup AS (
        SELECT '2013-01-01' AS holiday_date, '2013' AS year, 'New Year''s Day' AS holiday_name UNION ALL
        SELECT '2013-09-02', '2013', 'Labor Day' UNION ALL
        SELECT '2014-01-01', '2014', 'New Year''s Day' UNION ALL
        SELECT '2015-09-07', '2015', 'Labor Day' UNION ALL
        SELECT '2016-01-01', '2016', 'New Year''s Day' UNION ALL
        SELECT '2016-09-05', '2016', 'Labor Day' UNION ALL
        SELECT '2017-01-01', '2017', 'New Year''s Day' UNION ALL
        SELECT '2017-01-02', '2017', 'New Year''s Day (Observed)' UNION ALL
        SELECT '2017-09-04', '2017', 'Labor Day' UNION ALL
        SELECT '2018-01-01', '2018', 'New Year''s Day' UNION ALL
        SELECT '2018-09-03', '2018', 'Labor Day'
    ),
    hourly_clean AS (
        -- Deduplicate hours where multiple weather records exist for the same timestamp
        SELECT 
            substr(field8, 1, 10) AS date_str,
            field8 AS date_time,
            MAX(CAST(field9 AS INTEGER)) AS hourly_traffic,
            AVG(CASE WHEN CAST(field2 AS REAL) > 0 THEN CAST(field2 AS REAL) END) AS hourly_temp_k
        FROM Metro_Interstate_Traffic_Volume
        WHERE field8 != 'date_time'
        GROUP BY field8
    )
    SELECT 
        h.holiday_name,
        h.holiday_date,
        h.year,
        COUNT(c.date_time) AS hours_recorded,
        SUM(c.hourly_traffic) AS total_daily_traffic,
        ROUND(AVG(c.hourly_traffic), 1) AS avg_hourly_traffic,
        ROUND(AVG(c.hourly_temp_k) - 273.15, 1) AS avg_temp_celsius,
        ROUND(MIN(c.hourly_temp_k) - 273.15, 1) AS min_temp_celsius,
        ROUND(MAX(c.hourly_temp_k) - 273.15, 1) AS max_temp_celsius,
        ROUND((AVG(c.hourly_temp_k) - 273.15) * 9.0 / 5.0 + 32.0, 1) AS avg_temp_fahrenheit
    FROM holiday_lookup h
    LEFT JOIN hourly_clean c ON c.date_str = h.holiday_date
    GROUP BY h.holiday_name, h.holiday_date, h.year
    ORDER BY h.holiday_date;
	
	 SELECT * 
    FROM v_holiday_traffic_temp_comparison 
    WHERE year IN ('2015', '2016', '2017') ;
	
	
	
	 