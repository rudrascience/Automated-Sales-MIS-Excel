"""# Data Cleaning"""

## Changing column names

df = retail.copy()

df = df.rename(columns={
    "Invoice": "InvoiceNo",
    "Price": "UnitPrice",
    "Customer ID": "CustomerID"
})

df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "", regex=False)
)

"""## Convert Data Types"""

df["InvoiceNo"] = df["InvoiceNo"].astype("string")
df["StockCode"] = df["StockCode"].astype("string")
df["Description"] = df["Description"].astype("string")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"],errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"],errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"],errors="coerce")
df["CustomerID"] = pd.to_numeric(df["CustomerID"],errors="coerce")

"""## Remove exact duplicate records"""

original_count = len(df)
df = df.drop_duplicates()
duplicate_count = original_count - len(df)

print("Original records:", original_count)
print("Exact duplicates removed:", duplicate_count)

"""## Identify transaction types"""

df["IsCancellation"] = (df["InvoiceNo"].str.startswith("C", na=False))

df["TransactionType"] = np.select(
    [df["IsCancellation"],
     df["Quantity"] < 0,
     df["Quantity"] > 0
     ],
    ["Cancellation",
     "Return",
     "Sale"
    ],
    default="Review"
)

print("Final records:", len(df))
print(df["TransactionType"].value_counts())

"""## Revenue calculation"""

df["Revenue"] = (df["Quantity"] * df["UnitPrice"])

"""## Create analytical revenue columns"""

df["GrossSales"] = np.where(
    (~df["IsCancellation"]) &
    (df["Quantity"] > 0) &
    (df["UnitPrice" ] > 0),
    df["Revenue"],
    0
)

df["ReturnValue"] = np.where(
    (~df["IsCancellation"]) &
    (df["Quantity"] < 0),
    df["Revenue"],
    0
)

df["NetSales"] = (
    df["GrossSales"] + df["ReturnValue"]
)

"""## Date features"""

df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.strftime("%b")
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype("string")
df["DayName"] = df["InvoiceDate"].dt.day_name()

"""## Data quality flags"""

df["MissingCustomer"] = df["CustomerID"].isna()

df["DataQualityFlag"] = np.select(
    [
        df["InvoiceNo"].isna(),
        df["StockCode"].isna(),
        df["InvoiceDate"].isna(),
        df["UnitPrice"].isna(),
        df["UnitPrice"] <= 0,
        df["Quantity"].isna(),
        df["Quantity"] == 0
    ],
    [
        "Missing Invoice",
        "Missing Product",
        "Invalid Date",
        "Missing Price",
        "Invalid Price",
        "Missing Quantity",
        "Zero Quantity"
    ],
    default="Valid"
)

"""## Save cleaned dataset"""

OUTPUT_DIR = BASE_DIR / "data/processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_parquet(
    OUTPUT_DIR / "retail_cleaned.parquet",
    index=False
)

df.to_csv(
    OUTPUT_DIR / "retail_cleaned.csv",
    index=False
)

"""## Create a data quality report"""

quality_report = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Duplicate Records Removed",
        "Missing Invoice Numbers",
        "Missing Customer IDs",
        "Missing Product Descriptions",
        "Invalid Dates",
        "Invalid Prices",
        "Cancellation Records",
        "Return Records"
    ],

    "Value": [
        original_count,
        duplicate_count,
        df["InvoiceNo"].isna().sum(),
        df["CustomerID"].isna().sum(),
        df["Description"].isna().sum(),
        df["InvoiceDate"].isna().sum(),
        (df["UnitPrice"] <= 0).sum(),
        df["IsCancellation"].sum(),
        (df["TransactionType"] == "Return").sum()
    ]
})

quality_report.to_excel(
    OUTPUT_DIR / "data_quality_report.xlsx",
    index=False
)

print(quality_report)
