
WITH customer_metrics AS (
    SELECT
        "Customer ID" AS customer_id,

        SUM("Revenue") AS lifetime_revenue,

        COUNT(DISTINCT "Invoice") AS total_orders,

        SUM("Revenue") /
        NULLIF(COUNT(DISTINCT "Invoice"), 0)
            AS average_order_value,

        MIN("InvoiceDate"::timestamp) AS first_purchase,

        MAX("InvoiceDate"::timestamp) AS last_purchase

    FROM ecommerce.sales

    WHERE "Customer ID" IS NOT NULL

    GROUP BY "Customer ID"
)

SELECT
    customer_id,

    ROUND(lifetime_revenue::numeric, 2)
        AS lifetime_revenue,

    total_orders,

    ROUND(average_order_value::numeric, 2)
        AS average_order_value,

    first_purchase,

    last_purchase,

    (last_purchase::date - first_purchase::date)
        AS customer_lifetime_days

FROM customer_metrics

ORDER BY lifetime_revenue DESC;
