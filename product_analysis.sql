-- Top 10 Products

SELECT
    stock_code,
    description,
    SUM(gross_sales) AS total_revenue,
    SUM(quantity) AS total_units

FROM vw_sales
WHERE quantity > 0
GROUP BY
    stock_code,
    description
ORDER BY total_revenue DESC
LIMIT 10;

-- Country Wise Revenue

SELECT
    country,
    SUM(net_sales) AS net_revenue,
    COUNT(DISTINCT customer_id) AS customers,
    COUNT(DISTINCT invoice_no) AS orders
FROM vw_sales
GROUP BY country
ORDER BY net_revenue DESC;
