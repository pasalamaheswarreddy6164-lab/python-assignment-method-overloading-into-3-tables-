import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas


def load_to_snowflake(df, payer):

    # Decide table name
    if payer.lower() == "anthem":
        table = "ANTHEM_TABLE"
    elif payer.lower() == "cigna":
        table = "CIGNA_TABLE"
    else:
        table = "GENERIC_CLAIMS"

    
    df.columns = df.columns.str.upper()


    conn = snowflake.connector.connect(
        user="MAHESWARREDDY4073",
        password="Mahesh@34264073",
        account="GDFJGEZ-SN68916",
        warehouse="COMPUTE_WH",
        database="PROJECTDB",
        schema="PROJECTSCHEMA"
    )

    print("Connected to Snowflake")

    success, nchunks, nrows, _ = write_pandas(
        conn,
        df,
        table_name=table
    )

    if success:
        print(f" Loaded {nrows} rows into {table}")
    else:
        print(" Load failed")

    conn.close()
