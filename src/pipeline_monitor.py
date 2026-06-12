from src.db_connection import get_connection
from datetime import datetime


def log_pipeline_run(status, records_processed, execution_time):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO pipeline_runs
    (run_timestamp, status, records_processed, execution_time)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        datetime.now(),
        status,
        records_processed,
        execution_time
    )

    cursor.execute(query, values)
    connection.commit()

    print("Pipeline run logged successfully!")

    cursor.close()
    connection.close()