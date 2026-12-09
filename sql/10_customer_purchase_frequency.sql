
-- 10. Customer Purchase Frequency Analysis

WITH customer_orders AS (
    SELECT
        "Customer ID",
        COUNT(DISTINCT "Invoice") AS total_orders
    FROM ecommerce.sales
    WHERE "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
)

SELECT
    CASE
        WHEN total_orders = 1 THEN '1 Order'
        WHEN total_orders BETWEEN 2 AND 5 THEN '2-5 Orders'
        WHEN total_orders BETWEEN 6 AND 10 THEN '6-10 Orders'
        ELSE 'More than 10 Orders'
    END AS purchase_frequency,

    COUNT(*) AS customer_count,

    ROUND(AVG(total_orders)::numeric, 2) AS average_orders

FROM customer_orders
GROUP BY purchase_frequency
ORDER BY MIN(total_orders);
