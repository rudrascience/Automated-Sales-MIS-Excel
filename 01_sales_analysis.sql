SELECT COUNT(*)
FROM retail_transactions;

SELECT *
FROM retail_transactions
LIMIT 5;

-- Creating Sales Performance view

CREATE OR REPLACE VIEW vw_sales AS
SELECT
    "InvoiceNo" AS invoice_no,
    "StockCode" AS stock_code,
    "Description" AS description,
    "Quantity" AS quantity,
    "InvoiceDate" AS invoice_date,
    "UnitPrice" AS unit_price,
    "CustomerID" AS customer_id,
    "Country" AS country,

    "GrossSales" AS gross_sales,
    "ReturnValue" AS return_value,
    "NetSales" AS net_sales

FROM retail_transactions

WHERE "IsCancellation" = FALSE;

-- Monthly Revenue Analysis

SELECT
    DATE_TRUNC('month', invoice_date) AS month,
    SUM(gross_sales) AS gross_revenue,
    SUM(return_value) AS return_value,
    SUM(net_sales) AS net_revenue,
    COUNT(DISTINCT invoice_no)
        FILTER (WHERE quantity > 0) AS total_orders
FROM vw_sales
GROUP BY DATE_TRUNC('month', invoice_date)
ORDER BY month;
