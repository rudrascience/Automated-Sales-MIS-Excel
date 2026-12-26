-- Customer Purchase Analysis

SELECT
  customer_id,
  COUNT(DISTINCT invoice_no) AS total_orders,
  SUM(gross_sales) AS total_spending,
  MAX(invoice_date) AS last_purchase_date,
  AVG(unit_price) AS average_unit_price
FROM vw_sales
WHERE customer_id IS NOT NULL
  AND quantity > 0
GROUP BY customer_id
ORDER BY total_spending DESC;
