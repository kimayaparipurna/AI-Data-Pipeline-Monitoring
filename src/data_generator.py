from faker import Faker
import pandas as pd
import random


def generate_data():

    fake = Faker()

    products = [
        "Laptop",
        "Keyboard",
        "Mouse",
        "Monitor",
        "Headphones",
        "Webcam",
        "Tablet",
        "Smartphone"
    ]

    sales_data = []

    for order_id in range(1, 1001):

        record = {
            "order_id": order_id,
            "customer_id": random.randint(1000, 9999),
            "product": random.choice(products),
            "quantity": random.randint(1, 5),
            "price": round(random.uniform(500, 50000), 2),
            "order_date": fake.date_between(
                start_date="-1y",
                end_date="today"
            )
        }

        sales_data.append(record)

    df = pd.DataFrame(sales_data)

    df.to_csv("sales_data.csv", index=False)

    print("Data generation completed.")