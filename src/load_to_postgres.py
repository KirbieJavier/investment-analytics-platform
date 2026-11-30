import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

from load_data import funds, cashflows, valuations


load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


connection_string = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(connection_string)


print("\nConnecting to PostgreSQL...")

with engine.connect():
    print("Connection successful.")


print("\nLoading tables...")

funds.to_sql(
    "funds",
    engine,
    if_exists="replace",
    index=False
)

cashflows.to_sql(
    "cashflows",
    engine,
    if_exists="replace",
    index=False
)

valuations.to_sql(
    "valuations",
    engine,
    if_exists="replace",
    index=False
)

print("Funds loaded:", len(funds))
print("Cashflows loaded:", len(cashflows))
print("Valuations loaded:", len(valuations))

print("\nPostgreSQL load completed successfully.")