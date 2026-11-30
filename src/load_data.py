from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA = PROJECT_ROOT / "data" / "raw"


def load_csv(filename):
    filepath = RAW_DATA / filename
    return pd.read_csv(filepath)


def inspect_data(name, dataframe):
    print(f"\n--- {name} ---")
    print(f"Rows: {len(dataframe)}")
    print(f"Columns: {len(dataframe.columns)}")
    print(f"Missing values: {dataframe.isnull().sum().sum()}")
    print(f"Duplicate rows: {dataframe.duplicated().sum()}")

    print("\nPreview:")
    print(dataframe.head())


funds = load_csv("funds.csv")
cashflows = load_csv("cashflows.csv")
valuations = load_csv("valuations.csv")

inspect_data("Funds", funds)
inspect_data("Cashflows", cashflows)
inspect_data("Valuations", valuations)