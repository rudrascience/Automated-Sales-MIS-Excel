-- Month over month revenue growth
WITH monthly_revenue AS (
    SELECT
    DATE_TRUNC('month', invoice_date) AS month,
    SUM(net_sales) AS revenue
    FROM vw_sales
    GROUP BY DATE_TRUNC('month', invoice_date)
),

revenue_comparison AS (
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue
    FROM monthly_revenue
)

SELECT
    month,
    revenue,
    previous_month_revenue,
    ROUND(((revenue - previous_month_revenue)
            / NULLIF(previous_month_revenue, 0)) * 100,2
    ) AS growth_percentage

FROM revenue_comparison
ORDER BY month;

-- Rank Products by revenue

SELECT
    stock_code,
    description,
    SUM(gross_sales) AS revenue,
    RANK() OVER (ORDER BY SUM(gross_sales) DESC) AS product_rank

FROM vw_sales
WHERE quantity > 0
GROUP BY
    stock_code,
    description;

-- Identify repeat customers

SELECT
    customer_id,
    COUNT(DISTINCT invoice_no) AS order_count,
    SUM(gross_sales) AS total_spending,
    CASE
        WHEN COUNT(DISTINCT invoice_no) = 1
        THEN 'One-Time Customer'
        WHEN COUNT(DISTINCT invoice_no) BETWEEN 2 AND 5
        THEN 'Repeat Customer'

        ELSE 'Frequent Customer'
    END AS customer_category

FROM vw_sales
WHERE customer_id IS NOT NULL
  AND quantity > 0
GROUP BY customer_id
ORDER BY order_count DESC;

-- Calculate return rates by product

SELECT
    stock_code,
    description,
    SUM(CASE
    WHEN quantity > 0 THEN quantity
    ELSE 0
    END
    ) AS units_sold,

    SUM(
    CASE
    WHEN quantity < 0 THEN ABS(quantity)
    ELSE 0
    END
    ) AS units_returned,

    ROUND(100.0 * SUM(CASE
    WHEN quantity < 0 THEN ABS(quantity)
    ELSE 0
    END) / NULLIF(SUM(CASE
    WHEN quantity > 0 THEN quantity
    ELSE 0
    END),0),2
    ) AS return_rate

FROM vw_sales
GROUP BY
    stock_code,
    description
ORDER BY return_rate DESC;
