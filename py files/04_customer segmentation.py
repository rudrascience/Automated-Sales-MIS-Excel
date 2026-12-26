"""# Customer Segmentation using RFM analysis"""
"""
- Recency: Days since last purchase.
- Frequency: Number of unique invoices.
- Monetary: Total amount spent.

Business questions:
1. Who are the most valuable customers?
2. Which customers have not purchased recently?
3. Which customers purchase frequently?
4. Which customers should receive retention campaigns?
5. Which customer segment contributes the most revenue?
"""

df = pd.read_parquet(
    "data/processed/retail_cleaned.parquet"
)

# Only valid positive sales for RFM
sales = df[
    (~df["IsCancellation"]) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (df["CustomerID"].notna())
].copy()

# Reference date: one day after the last transaction
reference_date = (
    sales["InvoiceDate"].max()
    + pd.Timedelta(days=1)
)

# Customer-level aggregation
rfm = sales.groupby("CustomerID").agg(
    Recency=(
        "InvoiceDate",
        lambda x: (reference_date - x.max()).days
    ),

    Frequency=("InvoiceNo", "nunique"),

    Monetary=("GrossSales", "sum")
).reset_index()

# Create RFM scores
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

# Simple customer segmentation
rfm["Segment"] = np.select(
    [
        (rfm["R_Score"] >= 4) &
        (rfm["F_Score"] >= 4) &
        (rfm["M_Score"] >= 4),

        (rfm["R_Score"] >= 3) &
        (rfm["F_Score"] >= 4),

        (rfm["R_Score"] <= 2) &
        (rfm["F_Score"] >= 3),

        (rfm["R_Score"] <= 2) &
        (rfm["F_Score"] <= 2)
    ],
    [
        "Champions",
        "Loyal Customers",
        "At Risk",
        "Hibernating"
    ],
    default="Potential Loyalists"
)

rfm.to_csv(
    "data/processed/customer_rfm.csv",
    index=False
)

print(rfm.head(10))

print(
    rfm["Segment"].value_counts()
)
