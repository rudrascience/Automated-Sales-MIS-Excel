"""# Load python cleaned data into DuckDB"""

import duckdb
con = duckdb.connect(
    database = "retail_sales.duckdb",
    read_only=False
)
print("DuckDB Connected")

# Register the pandas DataFrame 'df' as a virtual table in DuckDB
con.register("retail_transactions", df)