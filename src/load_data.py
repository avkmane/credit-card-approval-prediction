import pandas as pd
from src.download_data import download_dataset

def load_raw_data():
    path = download_dataset()

    app_path = path / "application_record.csv"
    credit_path = path / "credit_record.csv"

    application = pd.read_csv(app_path)
    credit = pd.read_csv(credit_path)

    return application, credit

if __name__ == "__main__":
    app, credit = load_raw_data()
    print("application shape:", app.shape)
    print("credit shape:", credit.shape)
    print(app.head())
    print(credit.head())