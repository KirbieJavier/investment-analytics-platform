import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA = PROJECT_ROOT / "data" / "raw"


funds = pd.read_csv(RAW_DATA / "funds.csv")

cashflows = pd.read_csv(
    RAW_DATA / "cashflows.csv",
    parse_dates=["date"]
)

valuations = pd.read_csv(
    RAW_DATA / "valuations.csv",
    parse_dates=["date"]
)


def test_fund_ids_are_unique():
    assert funds["fund_id"].is_unique


def test_no_missing_fund_ids():
    assert funds["fund_id"].notna().all()


def test_commitments_are_positive():
    assert (funds["commitment"] > 0).all()


def test_transaction_ids_are_unique():
    assert cashflows["transaction_id"].is_unique


def test_cashflow_funds_exist():
    assert cashflows["fund_id"].isin(
        funds["fund_id"]
    ).all()


def test_valuation_funds_exist():
    assert valuations["fund_id"].isin(
        funds["fund_id"]
    ).all()


def test_transaction_types_are_valid():
    allowed_types = [
        "Contribution",
        "Distribution"
    ]

    assert cashflows["type"].isin(
        allowed_types
    ).all()


def test_contributions_are_negative():
    contributions = cashflows[
        cashflows["type"] == "Contribution"
    ]

    assert (contributions["amount"] < 0).all()


def test_distributions_are_positive():
    distributions = cashflows[
        cashflows["type"] == "Distribution"
    ]

    assert (distributions["amount"] > 0).all()


def test_nav_is_non_negative():
    assert (valuations["nav"] >= 0).all()