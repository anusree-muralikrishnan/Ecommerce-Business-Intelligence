
WITH customer_revenue AS (
    SELECT
        "Customer ID" AS customer_id,
        SUM("Revenue") AS lifetime_revenue,
        COUNT(DISTINCT "Invoice") AS total_orders
    FROM ecommerce.sales
    WHERE "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
),

customer_segments AS (
    SELECT
        customer_id,
        lifetime_revenue,
        total_orders,

        NTILE(4) OVER (
            ORDER BY lifetime_revenue
        ) AS value_quartile

    FROM customer_revenue
)

SELECT
    customer_id,

    ROUND(lifetime_revenue::numeric, 2)
        AS lifetime_revenue,

    total_orders,

    value_quartile,

    CASE
        WHEN value_quartile = 4 THEN 'High Value'
        WHEN value_quartile = 3 THEN 'Medium-High Value'
        WHEN value_quartile = 2 THEN 'Medium-Low Value'
        ELSE 'Low Value'
    END AS customer_segment

FROM customer_segments

ORDER BY lifetime_revenue DESC;
