import streamlit as st
import pandas as pd
import plotly.express as px

import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.db_connection import get_connection


st.set_page_config(
    page_title="AI Data Pipeline Monitoring",
    layout="wide"
)

st.title("AI Data Pipeline Monitoring Dashboard")
st.caption("Real-time ETL pipeline monitoring, data quality tracking, and alert management.")

connection = get_connection()

pipeline_runs = pd.read_sql(
    "SELECT * FROM pipeline_runs ORDER BY run_timestamp DESC",
    connection
)

quality_results = pd.read_sql(
    "SELECT * FROM data_quality_results ORDER BY check_time DESC",
    connection
)

alerts = pd.read_sql(
    "SELECT * FROM pipeline_alerts ORDER BY alert_time DESC",
    connection
)

connection.close()

# KPI SECTION
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Pipeline Runs", len(pipeline_runs))

with col2:
    successful_runs = len(pipeline_runs[pipeline_runs["status"] == "SUCCESS"])
    st.metric("Successful Runs", successful_runs)

with col3:
    st.metric("Quality Checks", len(quality_results))

with col4:
    st.metric("Total Alerts", len(alerts))

st.divider()

# PIPELINE EXECUTION CHART
st.subheader("⏱ Pipeline Execution Time Trend")

if not pipeline_runs.empty:
    execution_chart = px.line(
        pipeline_runs.sort_values("run_timestamp"),
        x="run_timestamp",
        y="execution_time",
        markers=True,
        title="Pipeline Execution Time Over Runs"
    )

    st.plotly_chart(execution_chart, width="stretch")
else:
    st.info("No pipeline run data available.")

# QUALITY CHARTS
st.subheader(" Data Quality Trends")

if not quality_results.empty:
    quality_long = quality_results.melt(
        id_vars=["check_time"],
        value_vars=[
            "missing_values",
            "duplicate_records",
            "invalid_quantity",
            "invalid_price"
        ],
        var_name="quality_metric",
        value_name="count"
    )

    quality_chart = px.line(
        quality_long.sort_values("check_time"),
        x="check_time",
        y="count",
        color="quality_metric",
        markers=True,
        title="Data Quality Issues Over Time"
    )

    st.plotly_chart(quality_chart, width="stretch")
else:
    st.info("No quality results available.")

# ALERT SECTION
st.subheader("🚨 Recent Alerts")

if not alerts.empty:
    st.dataframe(
        alerts,
        width="stretch"
    )
else:
    st.success("No alerts detected.")

# RAW TABLES
with st.expander("View Raw Pipeline Runs"):
    st.dataframe(pipeline_runs, width="stretch")

with st.expander("View Raw Quality Results"):
    st.dataframe(quality_results, width="stretch")