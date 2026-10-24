-- Task 2.1
 WITH clean_data AS (
    SELECT CAST(traffic_volume AS REAL) AS volume
    FROM Metro_Interstate_Traffic_Volume
),
stats AS (
    SELECT 
        COUNT(*) AS count,
        AVG(volume) AS mean,
        MIN(volume) AS min_val,
        MAX(volume) AS max_val,
        MAX(volume) - MIN(volume) AS range,
        AVG(volume * volume) - (AVG(volume) * AVG(volume)) AS variance,
        SQRT(AVG(volume * volume) - (AVG(volume) * AVG(volume))) AS std_dev
    FROM clean_data
),
ordered AS (
    SELECT volume,
           ROW_NUMBER() OVER (ORDER BY volume) AS row_num,
           COUNT(*) OVER () AS total_rows
    FROM clean_data
),
median_calc AS (
    SELECT AVG(volume) AS median
    FROM ordered
    WHERE row_num IN ((total_rows + 1) / 2, (total_rows + 2) / 2)
)
SELECT 
    s.count,
    ROUND(s.mean, 2) AS mean,
    ROUND(m.median, 2) AS median,
    ROUND(s.std_dev, 2) AS std_dev,
    ROUND(s.variance, 2) AS variance,
    s.min_val,
    s.max_val,
    s.range
FROM stats s, median_calc m;
	
	-- Task 2.2
	WITH clean_data AS (
    SELECT 
        CAST(temp AS REAL) AS temp,
        CAST(traffic_volume AS REAL) AS volume
    FROM Metro_Interstate_Traffic_Volume
    WHERE temp > 0
),
stats AS (
    SELECT 
        COUNT(*) AS n,
        SUM(temp) AS sum_x,
        SUM(volume) AS sum_y,
        SUM(temp * volume) AS sum_xy,
        SUM(temp * temp) AS sum_x2,
        SUM(volume * volume) AS sum_y2
    FROM clean_data
)
SELECT 
    n AS total_records,
    ROUND(
        (n * sum_xy - sum_x * sum_y) / 
        (SQRT(n * sum_x2 - sum_x * sum_x) * SQRT(n * sum_y2 - sum_y * sum_y)), 
        4
    ) AS correlation_coefficient_r
FROM stats;
	
	
	  WITH clean_data AS (
        SELECT 
            CAST(temp AS REAL) AS x,
            CAST(traffic_volume AS REAL) AS y
        FROM Metro_Interstate_Traffic_Volume
        WHERE date_time != 'date_time'
          AND CAST(temp AS REAL) > 0   -- Filters out 10 sensor error records (0 Kelvin)
    ),
    stats AS (
        SELECT 
            COUNT(*) AS n,
            SUM(x) AS sum_x,
            SUM(y) AS sum_y,
            SUM(x * y) AS sum_xy,
            SUM(x * x) AS sum_x2,
            SUM(y * y) AS sum_y2
        FROM clean_data
    )
    SELECT 
        n AS total_records,
        ROUND(
            (n * sum_xy - sum_x * sum_y) / 
            (SQRT(n * sum_x2 - sum_x * sum_x) * SQRT(n * sum_y2 - sum_y * sum_y)), 
            4
        ) AS correlation_coefficient_r,
        CASE 
            WHEN ABS((n * sum_xy - sum_x * sum_y) / (SQRT(n * sum_x2 - sum_x * sum_x) * SQRT(n * sum_y2 - sum_y *
  sum_y))) < 0.2 THEN 'Very Weak / Negligible'
            WHEN ABS((n * sum_xy - sum_x * sum_y) / (SQRT(n * sum_x2 - sum_x * sum_x) * SQRT(n * sum_y2 - sum_y *
  sum_y))) < 0.4 THEN 'Weak'
            WHEN ABS((n * sum_xy - sum_x * sum_y) / (SQRT(n * sum_x2 - sum_x * sum_x) * SQRT(n * sum_y2 - sum_y *
  sum_y))) < 0.6 THEN 'Moderate'
            ELSE 'Strong'
        END AS relationship_strength
    FROM stats;
	
	
	-- Task 2.2 updated
	WITH clean_data AS (
    SELECT 
        CAST(temp AS REAL) AS temp,
        CAST(traffic_volume AS REAL) AS volume
    FROM Metro_Interstate_Traffic_Volume
    WHERE temp > 0
),
stats AS (
    SELECT 
        COUNT(*) AS n,
        SUM(temp) AS sum_x,
        SUM(volume) AS sum_y,
        SUM(temp * volume) AS sum_xy,
        SUM(temp * temp) AS sum_x2,
        SUM(volume * volume) AS sum_y2
    FROM clean_data
),
calc AS (
    SELECT 
        n AS total_records,
        ROUND(
            (n * sum_xy - sum_x * sum_y) / 
            (SQRT(n * sum_x2 - sum_x * sum_x) * SQRT(n * sum_y2 - sum_y * sum_y)), 
            4
        ) AS r
    FROM stats
)
SELECT 
    total_records,
    r AS correlation_coefficient_r,
    CASE 
        WHEN r > 0 THEN 'Positive'
        WHEN r < 0 THEN 'Negative'
        ELSE 'None / Zero'
    END AS relationship_direction,
    CASE 
        WHEN ABS(r) >= 0.70 THEN 'Strong'
        WHEN ABS(r) >= 0.40 THEN 'Moderate'
        WHEN ABS(r) >= 0.20 THEN 'Weak'
        ELSE 'Very Weak / Negligible'
    END AS relationship_strength
FROM calc;