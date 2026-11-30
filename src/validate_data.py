from load_data import funds, cashflows, valuations


def validate_funds(df):
    errors = []

    if df["fund_id"].duplicated().any():
        errors.append("Duplicate fund IDs found.")

    if df["fund_id"].isnull().any():
        errors.append("Missing fund IDs found.")

    if (df["commitment"] <= 0).any():
        errors.append("Commitment must be greater than zero.")

    if not df["vintage_year"].between(1900, 2100).all():
        errors.append("Invalid vintage year found.")

    return errors


def validate_cashflows(df, valid_fund_ids):
    errors = []

    if df["transaction_id"].duplicated().any():
        errors.append("Duplicate transaction IDs found.")

    invalid_funds = ~df["fund_id"].isin(valid_fund_ids)
    if invalid_funds.any():
        errors.append("Cashflow contains unknown fund IDs.")

    valid_types = ["Contribution", "Distribution"]

    if not df["type"].isin(valid_types).all():
        errors.append("Invalid transaction type found.")

    contributions = df["type"] == "Contribution"
    if (df.loc[contributions, "amount"] >= 0).any():
        errors.append("Contributions must be negative.")

    distributions = df["type"] == "Distribution"
    if (df.loc[distributions, "amount"] <= 0).any():
        errors.append("Distributions must be positive.")

    return errors


def validate_valuations(df, valid_fund_ids):
    errors = []

    invalid_funds = ~df["fund_id"].isin(valid_fund_ids)
    if invalid_funds.any():
        errors.append("Valuations contain unknown fund IDs.")

    if (df["nav"] < 0).any():
        errors.append("NAV cannot be negative.")

    return errors


valid_fund_ids = funds["fund_id"]

all_errors = []

all_errors.extend(validate_funds(funds))
all_errors.extend(validate_cashflows(cashflows, valid_fund_ids))
all_errors.extend(validate_valuations(valuations, valid_fund_ids))

print("\n=== DATA VALIDATION ===")

if all_errors:
    print("Validation FAILED")

    for error in all_errors:
        print(f"- {error}")
else:
    print("Validation PASSED")
    print("No data-quality issues detected.")