import pandas as pd
from src.db_connection import get_connection


connection = get_connection()

cursor = connection.cursor()

df = pd.read_csv("sales_data.csv")

insert_query = """
INSERT IGNORE INTO sales_data
(order_id, customer_id, product, quantity, price, order_date)
VALUES (%s, %s, %s, %s, %s, %s)
"""

for _, row in df.iterrows():

    values = (
        int(row["order_id"]),
        int(row["customer_id"]),
        str(row["product"]),
        int(row["quantity"]),
        float(row["price"]),
        str(row["order_date"])
    )

    cursor.execute(insert_query, values)

connection.commit()

print(f"{len(df)} records loaded successfully!")

cursor.close()
connection.close()