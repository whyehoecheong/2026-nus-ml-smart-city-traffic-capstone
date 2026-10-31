# Metro Interstate Traffic Analytics Application

This project is an end-to-end Python-based data analytics and engineering application designed to clean, transform, visualize, and query traffic patterns from the Metro Interstate Traffic Volume dataset.

---

## 1. Project Structure

```text
├── Metro_Interstate_Traffic_Volume.csv  # Raw dataset
├── pipeline.py                          # Task 1: Robust Data Pipeline (Cleaning & Imputation)
├── feature_engineering.py               # Task 2: Advanced transformations & Target Binning
├── visualizations.py                    # Task 3: Matplotlib & Seaborn Chart Visualizations
├── app.py                               # Task 4: Interactive Command-Line Analytics App
├── pipeline.log                         # Run execution log database (Created at runtime)
├── plots/                               # Saved visualization directory
│   ├── traffic_by_hour_weekend.png
│   ├── temp_vs_traffic.png
│   └── congestion_distribution.png
└── README.md                            # Project documentation (This file)
```

---

## 2. Installation and How to Run

### Prerequisites
Make sure Python 3.8+ is installed with the required libraries:
```bash
pip install pandas numpy matplotlib seaborn
```

### Running the Full Pipeline
You can run the application directly from the terminal. The app automatically runs the pipeline, transforms features, saves the figures, and processes your queries.

#### Query 1: Traffic Lookup for a Specific DateTime
```bash
python app.py query-datetime "2018-09-30 23:00:00"
```

#### Query 2: Retrieve Periods of High Traffic
```bash
python app.py high-traffic --threshold 6000
```

#### Query 3: Recommend Light-Traffic Travel Windows
```bash
python app.py recommend-travel 0
```
*(Note: Days of the week are mapped from 0 for Monday to 6 for Sunday)*

---

## 3. Logging Architecture & Configuration

Our logging environment complies with strict software engineering requirements, utilizing dedicated standard library module loggers instead of root configurations inside individual files.

### Configuration Details
* **Handlers**: The configuration is initialized solely inside the entry point (`app.py`). It sets up a **dual-stream handler setup**:
  1. **Console Stream**: Standard outputs directed to the terminal screen, displaying messages at the `INFO` level and above for general tracking.
  2. **File Handler (`pipeline.log`)**: Appends comprehensive structural traces down to the detailed `DEBUG` level for debugging and auditing.
* **Formatter Pattern**:
  ```text
  %(asctime)s - %(name)s - %(levelname)s - %(message)s
  ```
  Every record is timestamped, identifies the exact module source file (e.g., `pipeline` or `TrafficApp`), defines the criticality tier, and presents a detailed trace statement.

### Log Level Mappings
We utilize standard log levels meaningfully across our codebase:

| Level | Meaning / Context in Project | Source Examples |
| :--- | :--- | :--- |
| **DEBUG** | Fine-grained values primarily used for code troubleshooting. | Logs calculated quartile thresholds ($Q_{25}, Q_{50}, Q_{75}$) during traffic target classification in `feature_engineering.py`. |
| **INFO** | Normal, expected workflow milestones and run execution checkpoints. | Confirming raw file loading metrics, schema verification passes, completed feature engineering, and file save locations inside `visualizations.py`. |
| **WARNING** | Unexpected but gracefully handled and recovered anomalies. | Removing duplicate records, identifying impossible 0K temperatures or massive rainfall anomalies, and running localized group imputation in `pipeline.py`. |
| **ERROR** | Unrecoverable command problems or faulty runtime parameters. | Logging invalid date/time values or out-of-bounds weekday choices inside `app.py` without raising raw interpreter tracebacks.
