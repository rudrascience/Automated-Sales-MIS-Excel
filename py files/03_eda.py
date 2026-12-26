"""# EDA

## Overall business KPIs
"""

df = pd.read_parquet(
    "data/processed/retail_cleaned.parquet"
)

sales = df[
    (~df["IsCancellation"]) &
    (df["UnitPrice"] > 0)
]

total_revenue = sales["NetSales"].sum()

total_orders = sales.loc[
    sales["Quantity"] > 0,
    "InvoiceNo"
].nunique()

total_customers = sales["CustomerID"].nunique()

total_units = sales.loc[
    sales["Quantity"] > 0,
    "Quantity"
].sum()

average_order_value = (
    total_revenue / total_orders
    if total_orders else 0
)

print("Total Net Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Units Sold:", total_units)
print("Average Order Value:", average_order_value)

"""## Monthly Sales Analysis"""

monthly_sales = (
    sales.groupby("YearMonth")["NetSales"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=monthly_sales,
    x="YearMonth",
    y="NetSales",
    marker="o"
)

plt.title("Monthly Retail Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Net Sales (£)")
plt.xticks(rotation=45)

plt.tight_layout()

# Ensure that the destination directory exists before saving
charts_dir = Path("reports/charts")
charts_dir.mkdir(parents=True, exist_ok=True)

plt.savefig(
    charts_dir / "monthly_sales.png"
)

plt.show()

"""## Top 10 Products"""

top_products = (
    sales[sales["Quantity"] > 0]
    .groupby("Description")
    .agg(
        Total_Revenue=("GrossSales", "sum"),
        Total_Quantity=("Quantity", "sum")
    )
    .sort_values(
        "Total_Revenue",
        ascending=False
    )
    .head(10)
)

print(top_products)

"""## Country wise Revenue"""

country_sales = (
    sales.groupby("Country")
    .agg(
        Revenue=("NetSales", "sum"),
        Customers=("CustomerID", "nunique"),
        Orders=("InvoiceNo", "nunique")
    )
    .sort_values(
        "Revenue",
        ascending=False
    )
)

print(country_sales.head(10))

"""## Weekday sales analysis"""

weekday_sales = (
    sales.groupby("DayName")["NetSales"]
    .sum()
    .reset_index()
)

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

weekday_sales["DayName"] = pd.Categorical(
    weekday_sales["DayName"],
    categories=weekday_order,
    ordered=True
)

weekday_sales = weekday_sales.sort_values("DayName")

print(weekday_sales)