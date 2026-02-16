import argparse
import pandas as pd
from datetime import datetime

from snowflake_loader import load_to_snowflake


# Function Overloading

def prepare_dataframe(data):

    if isinstance(data, str):
        print("Reading data from CSV file...")
        return pd.read_csv(data)

    elif isinstance(data, list):
        print("Creating DataFrame from manual input...")
        return pd.DataFrame(data)

    else:
        raise ValueError("Unsupported input type")


# Data Processing

def transform_data(df, payer):

    df["ingestion_timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    payer = payer.lower()

    if payer == "anthem":
        df["claim_amount"] = df["claim_amount"] * 1.05

    elif payer == "cigna":
        df["claim_amount"] = df["claim_amount"] * 0.98

    return df

# Argument Parser

def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Multi-Source Payer Loader"
    )

    parser.add_argument(
        "--source",
        type=str,
        help="Path to CSV file"
    )

    parser.add_argument(
        "--payer",
        required=True,
        choices=["anthem", "cigna", "manual"],
        help="Payer name"
    )

    return parser.parse_args()

# Main Function

def main():

    args = parse_arguments()

    # -------- Manual Input --------
    if args.payer == "manual":
        manual_data = [
            {
                "member_id": 1,
                "claim_id": 101,
                "claim_amount": 500,
                "service_date": "2025-01-01",
                "payer_name": "manual"
            },
            {
                "member_id": 2,
                "claim_id": 102,
                "claim_amount": 1500,
                "service_date": "2025-01-02",
                "payer_name": "manual"
            }

        ]

        df = prepare_dataframe(manual_data)

    # -------- File Input --------
    else:
        if not args.source:
            raise ValueError("Provide --source for file input")

        df = prepare_dataframe(args.source)

    # Transform data
    df = transform_data(df, args.payer)

    # Show preview in terminal
    print("\n Data Preview:")
    print(df.head())

    # Load into Snowflake
    load_to_snowflake(df, args.payer)


if __name__ == "__main__":
    main()
