
-- 7. Repeat Customer Analysis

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
        WHEN total_orders = 1 THEN 'One-time Customer'
        ELSE 'Repeat Customer'
    END AS customer_type,

    COUNT(*) AS customer_count,

    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage_of_customers

FROM customer_orders
GROUP BY customer_type
ORDER BY customer_count DESC;
