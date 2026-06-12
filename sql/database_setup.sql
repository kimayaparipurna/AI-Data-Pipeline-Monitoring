CREATE DATABASE IF NOT EXISTS ai_pipeline_monitoring;

USE ai_pipeline_monitoring;

CREATE TABLE IF NOT EXISTS sales_data (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product VARCHAR(100),
    quantity INT,
    price DECIMAL(10,2),
    order_date DATE
);

CREATE TABLE IF NOT EXISTS pipeline_runs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    run_timestamp DATETIME,
    status VARCHAR(50),
    records_processed INT,
    execution_time FLOAT
);

CREATE TABLE IF NOT EXISTS data_quality_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    check_time DATETIME,
    missing_values INT,
    duplicate_records INT,
    invalid_quantity INT,
    invalid_price INT
);

CREATE TABLE IF NOT EXISTS pipeline_alerts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    alert_time DATETIME,
    alert_type VARCHAR(100),
    alert_message TEXT
);