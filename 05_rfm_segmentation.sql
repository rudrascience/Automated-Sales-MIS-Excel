-- Calculate RFM Segmentation

SELECT
    "Segment",
    COUNT(*) AS customer_count,
    SUM("Monetary") AS total_revenue,
    AVG("Monetary") AS average_customer_value
FROM customer_rfm
GROUP BY "Segment"
ORDER BY total_revenue DESC;
