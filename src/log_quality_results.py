from src.db_connection import get_connection
from datetime import datetime


def save_quality_results(report):

    connection = get_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO data_quality_results
    (
        check_time,
        missing_values,
        duplicate_records,
        invalid_quantity,
        invalid_price
    )
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (
        datetime.now(),
        int(report["missing_values"]),
        int(report["duplicate_records"]),
        int(report["invalid_quantity"]),
        int(report["invalid_price"])
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

    print("Quality results saved!")