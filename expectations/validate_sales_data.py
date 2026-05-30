"""
Great Expectations validation suite for the sales dataset.
"""
import great_expectations as gx
import pandas as pd


def load_data(filepath: str) -> pd.DataFrame:
    return pd.read_csv(filepath)


def build_expectation_suite(context, suite_name: str = "sales_data_suite"):
    suite = context.add_or_update_expectation_suite(expectation_suite_name=suite_name)
    return suite


def validate(filepath: str = "sample_data/sales_sample.csv"):
    context = gx.get_context()
    df      = load_data(filepath)

    validator = context.sources.pandas_default.read_dataframe(
        df,
        asset_name="sales_data",
        expectation_suite_name="sales_data_suite",
    )

    # Column existence
    validator.expect_column_to_exist("order_id")
    validator.expect_column_to_exist("product")
    validator.expect_column_to_exist("quantity")
    validator.expect_column_to_exist("price")
    validator.expect_column_to_exist("region")
    validator.expect_column_to_exist("order_date")

    # Nulls
    validator.expect_column_values_to_not_be_null("order_id")
    validator.expect_column_values_to_not_be_null("product")
    validator.expect_column_values_to_not_be_null("price")

    # Types and ranges
    validator.expect_column_values_to_be_of_type("quantity", "int64")
    validator.expect_column_values_to_be_between("price",    min_value=0, max_value=100000)
    validator.expect_column_values_to_be_between("quantity", min_value=1, max_value=10000)

    # Allowed values
    validator.expect_column_values_to_be_in_set(
        "region", ["US-EAST", "US-WEST", "EU", "APAC"]
    )

    # Uniqueness
    validator.expect_column_values_to_be_unique("order_id")

    results = validator.validate()
    print(f"\nValidation {'PASSED' if results.success else 'FAILED'}")
    print(f"Total expectations : {results.statistics['evaluated_expectations']}")
    print(f"Successful         : {results.statistics['successful_expectations']}")
    print(f"Failed             : {results.statistics['unsuccessful_expectations']}")
    return results


if __name__ == "__main__":
    validate()
