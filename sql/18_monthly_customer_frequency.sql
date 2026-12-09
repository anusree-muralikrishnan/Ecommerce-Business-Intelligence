
WITH customer_monthly_orders AS (
    SELECT
        "Customer ID" AS customer_id,

        DATE_TRUNC(
            'month',
            "InvoiceDate"::timestamp
        ) AS purchase_month,

        COUNT(DISTINCT "Invoice") AS monthly_orders

    FROM ecommerce.sales

    WHERE "Customer ID" IS NOT NULL

    GROUP BY
        "Customer ID",
        DATE_TRUNC('month', "InvoiceDate"::timestamp)
)

SELECT
    TO_CHAR(purchase_month, 'YYYY-MM') AS month,

    COUNT(DISTINCT customer_id) AS active_customers,

    SUM(monthly_orders) AS total_orders,

    ROUND(
        AVG(monthly_orders)::numeric,
        2
    ) AS average_orders_per_customer

FROM customer_monthly_orders

GROUP BY purchase_month

ORDER BY purchase_month;
