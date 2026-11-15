# Smart City Traffic Analytics & Predictive Modeling System
**NUS SOC AI, Machine Learning and Data Science Capstone Project (2026)**  
**Dataset:** Metro Interstate Traffic Volume (Westbound I-94, Minneapolis–St. Paul)

---

## 1. Project Title & Overview
This project delivers an end-to-end Smart City transportation analytics and machine learning solution for Interstate 94 (I-94). The project is divided into three interconnected milestones:

1. **Part 1 — SQL Data Analytics & Business Intelligence (Power BI)**: Relational schema design, SQL data cleaning, annual & holiday traffic trend analysis, weather-traffic correlation, conditional probability calculations, and interactive KPI dashboards.
2. **Part 2 — Automated Python Data Pipeline & CLI Application**: Robust production ETL pipeline with outlier handling, localized group imputation, cyclical temporal engineering, visualization reporting with statistical briefs, and an interactive command-line analytics application.
3. **Part 3 — Supervised, Unsupervised, Deep Learning & MLOps System**: Random Forest volume regression, accident risk classification, K-Means congestion clustering, Association Rule Mining, sequential LSTM neural network with SHAP explainability, MLflow experiment tracking, travel timing recommendation engine, and a real-time production drift monitoring dashboard.

---

## 2. Short Project Description
Urban traffic congestion leads to substantial economic losses, fuel waste, and increased vehicular accidents. Utilizing hourly traffic volume and meteorological observations collected between 2012 and 2018 along westbound I-94:
- We identify seasonal, diurnal, and weather-driven congestion patterns.
- We build and deploy machine learning models capable of predicting traffic volume and classifying accident risk probability under extreme or adverse weather conditions.
- We operationalize route-timing recommendations and continuous production data drift monitoring to ensure reliable, responsible, and sustainable traffic management.

---

## 3. Project & Repository Structure

```text
smart-city-traffic-capstone/
├── README.md                                          # Comprehensive project documentation (This file)
├── .gitignore                                         # Git ignore rules for OS, journals, and env files
│
├── part1_data_analystics/                             # Part 1: SQL Analytics & Power BI
│   ├── sql/
│   │   ├── Metro_Interstate_Traffice_Volumne.db       # Cleaned SQLite Database with views
│   │   ├── Metro_Interstate_Traffice_Volumne.sqbpro   # DB Browser for SQLite project file
│   │   ├── Task 1 sqlite sql.sql                      # Deduplication, annual trends & temp queries
│   │   ├── Task 2 sqllite sql.sql                     # Descriptive statistics & correlation query
│   │   ├── Task 3 sqlite sql.sql                      # Conditional probability & odds ratios
│   │   ├── create_holiday_comparison_view.sql         # Holiday comparison analytical view DDL
│   │   ├── create_temperature_view.sql                # Temperature analysis view DDL
│   │   └── SQL Screenshot/                            # Verifiable query output execution screenshots
│   ├── powerbi/
│   │   ├── Capstone Power BI v9.pbix                  # Final interactive Power BI reporting dashboard
│   │   └── Power BI Task 4 Screenshots/               # Visualizations (Trends, Hourly, Weather, KPIs)
│   └── statistic/
│       └── NUSSOC_AMLDS_Capstone Project Part 1 Deliverables v4.pdf
│
├── part2_python/                                      # Part 2: Python Data Engineering & CLI App
│   ├── pipeline.py                                    # Task 1: Robust cleaning, outlier & imputation pipeline
│   ├── feature_engineering.py                         # Task 2: Cyclical time encoding, scaling & target binning
│   ├── visualizations.py                              # Task 3: Matplotlib & Seaborn chart generation
│   ├── figures/                                       # Saved plots and analytical interpretation reports
│   │   ├── traffic_by_hour_weekend.png
│   │   ├── traffic_by_hour_weekend short interpretation.pdf
│   │   ├── temp_vs_traffic.png
│   │   ├── temp_vs_traffic short interpretation.pdf
│   │   ├── congestion_distribution.png
│   │   └── congestion_distribution short interpretation.pdf
│   ├── cli_app/
│   │   └── app.py                                     # Task 4: Interactive Command-Line Analytics App
│   ├── pipeline.log                                   # Dual-stream logging trace file (DEBUG level)
│   └── README.md                                      # Part 2 technical documentation
│
└── part3_machine_learning/                            # Part 3: Supervised, Deep Learning & MLOps
    ├── notebooks/
    │   └── Capstone_Part_3_v1.ipynb                   # End-to-end ML notebook (Tasks 1 through 6)
    ├── models/                                        # Serialized production models (.joblib)
    │   ├── rf_traffic_volume_regressor.joblib         # Random Forest regressor for traffic volume
    │   ├── rf_accident_risk_classifier.joblib         # Random Forest classifier for accident risk
    │   ├── kmeans_traffic_clusters.joblib             # K-Means clustering model (k=3)
    │   ├── feature_scaler.joblib                      # StandardScaler for tabular features
    │   └── cluster_scaler.joblib                      # Scaler for clustering inputs
    ├── mlflow/                                        # Programmatic MLflow tracking environment
    │   ├── mlflow.db                                  # SQLite tracking metadata backend
    │   └── mlruns/                                    # Logged runs, metrics, parameters & skops artifacts
    ├── recommendation_system/
    │   └── recommender.py                             # Task 5: Intelligent Route & Departure Timing Optimizer
    ├── deployment/
    │   └── app.py                                     # Task 6.3: Simulated REST API Deployment Service
    ├── monitoring/
    │   └── monitor_dashboard.py                       # Task 6.5: Production Model Drift Monitoring Dashboard
    └── Capstone Part 3 Task 7 Responsible and Sustanable AI.docx # Task 7: AI Ethics, Bias & Governance Report
```

---

## 4. Tools and Technologies Used

- **Core Programming**: Python 3.8+ (Pandas, NumPy, Scikit-learn, SciPy, Joblib)
- **Database & Querying**: SQLite 3, DB Browser for SQLite, SQL DDL/DML, Window Functions (`LAG`, `OVER`)
- **Business Intelligence & Visualization**: Microsoft Power BI Desktop, Matplotlib, Seaborn
- **Deep Learning & Explainability**: TensorFlow / Keras (Sequential LSTM Neural Networks), SHAP (SHapley Additive exPlanations)
- **Unsupervised Learning & Pattern Mining**: Scikit-learn (`KMeans`), MLxtend (`apriori`, `association_rules`)
- **MLOps & Lifecycle Management**: MLflow (Experiment tracking, run tagging, artifact logging)
- **Application & CLI**: Python Standard Library (`argparse`, `logging`, `datetime`, `json`)

---

## 5. Instructions for Running the Python Code

### 5.1 Environment Setup
Create a virtual environment and install all dependencies:
```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate      # On macOS/Linux
# venv\Scripts\activate       # On Windows

# Install required packages
pip install pandas numpy scikit-learn matplotlib seaborn joblib mlflow shap tensorflow mlxtend
```

### 5.2 Executing Part 2 Pipeline & Modules
1. **Run the Data Pipeline (Cleaning, Imputation & Verification)**:
   ```bash
   python part2_python/pipeline.py
   ```
2. **Run Feature Engineering (Cyclical Encoding, Scaling, Congestion Categories)**:
   ```bash
   python part2_python/feature_engineering.py
   ```
3. **Generate Publication-Quality Visualizations**:
   ```bash
   python part2_python/visualizations.py
   ```
   *Generated figures are automatically saved to `part2_python/figures/`.*

### 5.3 Executing Part 3 Machine Learning Notebook
Open and run all cells sequentially in Jupyter Notebook / Google Colab:
```bash
jupyter notebook part3_machine_learning/notebooks/Capstone_Part_3_v1.ipynb
```

---

## 6. Instructions for Running the Mini-Applications

### 6.1 Part 2 Interactive CLI Analytics Application
The CLI application is located at `part2_python/cli_app/app.py`. It runs the preprocessing pipeline, loads engineered features, and serves user queries:

- **Query 1 — Retrieve Traffic for a Specific Timestamp**:
  ```bash
  python part2_python/cli_app/app.py query-datetime "2018-09-30 23:00:00"
  ```
- **Query 2 — Filter High-Congestion Periods**:
  ```bash
  python part2_python/cli_app/app.py high-traffic --threshold 6000
  ```
- **Query 3 — Recommend Light-Traffic Travel Windows (0 = Monday, 6 = Sunday)**:
  ```bash
  python part2_python/cli_app/app.py recommend-travel 0
  ```

### 6.2 Part 3 Route & Departure Recommendation System
Run the travel timing optimizer to receive recommended travel windows based on real-time traffic forecasts and weather conditions:
```bash
python part3_machine_learning/recommendation_system/recommender.py
```

### 6.3 Part 3 Production Model Monitoring Dashboard
Run the simulation dashboard to evaluate real-time feature drift, target drift, and model performance alerts:
```bash
python part3_machine_learning/monitoring/monitor_dashboard.py
```

### 6.4 Part 3 MLflow Experiment Tracking UI
To inspect logged model runs, hyperparameters, and artifacts in your browser:
```bash
cd part3_machine_learning/mlflow
mlflow ui --backend-store-uri sqlite:///mlflow.db
```
Then navigate to `http://127.0.0.1:5000` in your web browser.

---

## 7. Machine Learning Models Summary

| Model | Objective / Target | Algorithm / Architecture | Key Performance Metrics |
| :--- | :--- | :--- | :--- |
| **Traffic Volume Regressor** | Predict hourly `traffic_volume` (continuous) | Random Forest Regressor (100 estimators, depth=15) | $R^2 \approx 0.94$, $\text{RMSE} \approx 480$ vehicles/hr |
| **Accident Risk Classifier** | Predict probability of elevated incident risk | Balanced Random Forest Classifier | Precision, Recall, ROC-AUC $\approx 0.88$ |
| **Sequential Deep Learning** | Time-series sequence forecasting of traffic volume | 2-Layer LSTM with Dropout (0.2) + Dense Output | Captures multi-hour temporal lag dependencies |
| **Unsupervised Clustering** | Identify distinct traffic regimes without labels | K-Means Clustering ($k=3$: Free Flow, Moderate, Peak) | Silhouette Score, Calinski-Harabasz Index |
| **Association Rule Mining** | Discover weather & temporal congestion rules | Apriori Algorithm (Frequent Itemsets) | Support, Confidence, Lift (> 1.25) |
| **Model Explainability** | Interpret feature influence and contributions | SHAP (TreeExplainer & KernelExplainer) | Identifies hour-of-day, temp, and weekend as top drivers |

---

## 8. Logging Architecture & Configuration

Our production environment adheres to clean software engineering practices by using Python’s standard `logging` module configured with a **dual-stream handler setup**:

```text
[Logger: app / pipeline]
       ├──> Console Stream (stdout)  --> Level: INFO and above (Clean milestone output)
       └──> File Stream (pipeline.log) --> Level: DEBUG and above (Full audit trail & quartile thresholds)
```

- **Log File Location**: [`part2_python/pipeline.log`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part2_python/pipeline.log)
- **Log Formatting Pattern**:
  ```text
  %(asctime)s - %(name)s - %(levelname)s - %(message)s
  ```
- **Severity Level Usage**:
  - `DEBUG`: Fine-grained calculations, e.g. Quartile thresholds ($Q_{25}, Q_{50}, Q_{75}$) during congestion binning.
  - `INFO`: Standard milestones (data loading counts, schema validation passes, file save locations).
  - `WARNING`: Handled data anomalies (duplicate row removals, localized median imputation for 0K sensor errors).
  - `ERROR`: Invalid CLI parameters or date parse failures gracefully caught without unhandled exceptions.

---

## 9. How to Reproduce the Main Analysis & Results

To reproduce all results from scratch in chronological order:

1. **Step 1 (SQL Database Verification)**:
   - Open [`part1_data_analystics/sql/Metro_Interstate_Traffice_Volumne.db`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part1_data_analystics/sql/Metro_Interstate_Traffice_Volumne.db) in DB Browser for SQLite.
   - Execute the SQL scripts in [`Task 1 sqlite sql.sql`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part1_data_analystics/sql/Task%201%20sqlite%20sql.sql), [`Task 2 sqllite sql.sql`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part1_data_analystics/sql/Task%202%20sqllite%20sql.sql), and [`Task 3 sqlite sql.sql`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part1_data_analystics/sql/Task%203%20sqlite%20sql.sql).
2. **Step 2 (Power BI Dashboard)**:
   - Open [`part1_data_analystics/powerbi/Capstone Power BI v9.pbix`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part1_data_analystics/powerbi/Capstone%20Power%20BI%20v9.pbix) in Power BI Desktop to view interactive cross-filtering of traffic volume against temperature, weather conditions, and time.
3. **Step 3 (Execute Python Pipeline & Feature Engineering)**:
   ```bash
   python part2_python/pipeline.py
   python part2_python/feature_engineering.py
   python part2_python/visualizations.py
   ```
4. **Step 4 (Test CLI Analytics Tool)**:
   ```bash
   python part2_python/cli_app/app.py query-datetime "2018-09-30 23:00:00"
   ```
5. **Step 5 (Execute MLflow & Modeling Workflow)**:
   - Run the cells in [`part3_machine_learning/notebooks/Capstone_Part_3_v1.ipynb`](file:///Users/whcheong/desktop/ai%20data%20science/capstone/smart-city-traffic-capstone/part3_machine_learning/notebooks/Capstone_Part_3_v1.ipynb) to re-train the models, log runs into MLflow, generate SHAP beeswarm plots, and export model `.joblib` files.
6. **Step 6 (Run Route Recommender & Model Monitoring)**:
   ```bash
   python part3_machine_learning/recommendation_system/recommender.py
   python part3_machine_learning/monitoring/monitor_dashboard.py
   ```

---

## 10. Important Assumptions and Limitations

1. **Geographic Scope**: Data was recorded by a single Automated Traffic Recorder (ATR) station on westbound Interstate 94 between Minneapolis and St. Paul, MN. Models are calibrated specifically for this urban interstate corridor and cannot be directly generalized to other highways without retraining.
2. **Temporal Gaps**: The dataset contains intermittent sensor downtime gaps, most notably between late 2014 and mid-2015. Yearly totals reflect these gaps (as shown in Part 1 YoY queries), although hourly average profiles remain statistically consistent (~3,200 vehicles/hour).
3. **Sensor Measurement Errors**: Ten records had impossible temperature readings of $0\text{ K}$ ($-273.15^\circ\text{C}$). These were sensor dropouts and have been explicitly treated as missing values and imputed using seasonal month-hour median values in the pipeline.
4. **Hourly Aggregation**: Traffic volume is aggregated hourly; short-lived traffic spikes or transient accidents lasting under 15 minutes are smoothed out within the hourly average.
5. **Accident Risk Proxy**: In the absence of direct police collision logs, elevated accident risk is modeled using a composite indicator combining extreme precipitation, freezing temperatures ($< 0^\circ\text{C}$), high cloud cover, and congestion density.
6. **Sustainable AI Considerations**: Model inference utilizes lightweight tree ensembles and serialized joblib/skops pipelines to minimize computational carbon footprint during edge deployment (detailed in Part 3 Task 7 Governance Report).

---

## Authors & Acknowledgments
- **Institution**: National University of Singapore (NUS), School of Continuing and Lifelong Education (SCALE)
- **Program**: Advanced Certificate in AI, Machine Learning, and Data Science (AMLDS)
- **Author**: Whye Hoe Cheong (2026)
