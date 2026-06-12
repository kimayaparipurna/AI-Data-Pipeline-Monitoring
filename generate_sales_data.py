from faker import Faker
import pandas as pd
import random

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

data = []

for order_id in range(1, 1001):
    data.append({
        "order_id": order_id,
        "customer_id": random.randint(1000, 9999),
        "product": random.choice(products),
        "quantity": random.randint(1, 5),
        "price": round(random.uniform(500, 50000), 2),
        "order_date": fake.date_between(
            start_date="-1y",
            end_date="today"
        )
    })

df = pd.DataFrame(data)

df.to_csv("sales_data.csv", index=False)

print("Dataset created successfully!")