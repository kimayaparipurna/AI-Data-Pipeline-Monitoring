import pandas as pd


def check_data_quality():

    df = pd.read_csv("sales_data.csv")

    missing_values = df.isnull().sum().sum()

    duplicate_records = df.duplicated().sum()

    invalid_quantity = len(df[df["quantity"] <= 0])

    invalid_price = len(df[df["price"] <= 0])

    print("Data Quality Check Completed")

    return {
        "missing_values": missing_values,
        "duplicate_records": duplicate_records,
        "invalid_quantity": invalid_quantity,
        "invalid_price": invalid_price
    }