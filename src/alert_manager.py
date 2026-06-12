from src.db_connection import get_connection
from datetime import datetime


def create_alert(alert_type, message):

    connection = get_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO pipeline_alerts
    (
        alert_time,
        alert_type,
        alert_message
    )
    VALUES (%s,%s,%s)
    """

    values = (
        datetime.now(),
        alert_type,
        message
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

    print("Alert Created!")