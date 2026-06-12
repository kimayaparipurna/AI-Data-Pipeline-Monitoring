# AI Data Pipeline Monitoring System

## Overview

AI Data Pipeline Monitoring System is an end-to-end Data Engineering project that simulates a production-grade ETL workflow with automated monitoring, data quality validation, alert management, and dashboard-based observability.

The system generates transactional sales data, validates data quality, loads records into MySQL, tracks pipeline execution metrics, stores quality check results, raises alerts when issues are detected, and visualizes operational metrics through a Streamlit dashboard.

---

## Architecture

```text
Data Generation
      ↓
Data Quality Validation
      ↓
MySQL Data Loading
      ↓
Pipeline Monitoring
      ↓
Quality Tracking
      ↓
Alert Generation
      ↓
Streamlit Dashboard
```

---

## Features

### Data Generation

* Synthetic sales dataset generation using Faker
* Configurable transaction volume
* Automated CSV creation

### Data Quality Validation

* Missing value detection
* Duplicate record detection
* Invalid quantity detection
* Invalid price detection

### ETL Pipeline

* Automated pipeline execution
* Data loading into MySQL
* End-to-end orchestration using Python

### Pipeline Monitoring

* Execution tracking
* Run status monitoring
* Processed record tracking
* Execution time measurement

### Data Quality Tracking

* Historical quality reports
* Persistent storage of validation results
* Trend analysis support

### Alert Management

* Automatic alert generation
* Missing value alerts
* Duplicate record alerts
* Alert history storage

### Interactive Dashboard

* KPI monitoring cards
* Pipeline execution trends
* Data quality trend analysis
* Alert management dashboard

---

## Tech Stack

### Programming

* Python

### Database

* MySQL

### Data Processing

* Pandas
* NumPy

### Synthetic Data Generation

* Faker

### Visualization

* Streamlit
* Plotly

### Configuration Management

* python-dotenv

---

## Database Tables

### sales_data

Stores processed sales transactions.

### pipeline_runs

Stores pipeline execution history.

### data_quality_results

Stores quality validation results.

### pipeline_alerts

Stores generated alerts.

---

## Project Structure

```text
AI-Data-Pipeline-Monitoring
│
├── dashboard/
│   └── app.py
│
├── sql/
│   └── database_setup.sql
│
├── screenshots/
│
├── src/
│   ├── data_generator.py
│   ├── data_quality.py
│   ├── load_to_mysql.py
│   ├── pipeline_monitor.py
│   ├── log_quality_results.py
│   ├── alert_manager.py
│   └── db_connection.py
│
├── .env.example
├── .gitignore
├── Requirements.txt
├── run_pipeline.py
└── sales_data.csv
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd AI-Data-Pipeline-Monitoring
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r Requirements.txt
```

---

## Database Setup

Run:

```sql
sql/database_setup.sql
```

Create a `.env` file:

```text
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=ai_pipeline_monitoring
```

---

## Running the Pipeline

```bash
python run_pipeline.py
```

---

## Running the Dashboard

```bash
streamlit run dashboard/app.py
```

---

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### Execution Time Trend

![Execution Trend](screenshots/execution_trend.png)

### Data Quality Trend

![Quality Trend](screenshots/quality_trend.png)

### Alert Monitoring

![Alert Monitoring](screenshots/alerts_table.png)

---

## Future Enhancements

* Docker containerization
* Apache Kafka integration
* Real-time streaming pipelines
* Apache Spark processing
* Cloud deployment
* CI/CD automation
* Advanced anomaly detection

---

## Author

Kimaya Paripurna
