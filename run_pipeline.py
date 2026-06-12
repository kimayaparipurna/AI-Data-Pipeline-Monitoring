from src.data_generator import generate_data
from src.data_quality import check_data_quality
from src.log_quality_results import save_quality_results
from src.alert_manager import create_alert
from src.pipeline_monitor import log_pipeline_run

import subprocess
import time

print("\n========== PIPELINE STARTED ==========\n")

start_time = time.time()

# Generate data
generate_data()

# Validate data
quality_report = check_data_quality()
save_quality_results(quality_report)
if quality_report["missing_values"] > 0:

    create_alert(
        "MISSING_VALUES",
        f"{quality_report['missing_values']} missing values detected"
    )

if quality_report["duplicate_records"] > 0:

    create_alert(
        "DUPLICATES",
        f"{quality_report['duplicate_records']} duplicates detected"
    )

print("\nQuality Report:")
print(quality_report)

# Load data into MySQL
subprocess.run(
    ["python", "-m", "src.load_to_mysql"]
)

subprocess.run(
    ["python", "-m", "src.pipeline_monitor"]
)

end_time = time.time()

execution_time = round(
    end_time - start_time,
    2
)

log_pipeline_run(
    status="SUCCESS",
    records_processed=1000,
    execution_time=execution_time
)
print(
    f"\nExecution Time: {execution_time} seconds"
)

print(
    "\n========== PIPELINE COMPLETED ==========\n"
)