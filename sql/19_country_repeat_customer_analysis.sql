
WITH customer_country_orders AS (
    SELECT
        "Country" AS country,
        "Customer ID" AS customer_id,

        COUNT(DISTINCT "Invoice") AS total_orders,

        SUM("Revenue") AS customer_revenue

    FROM ecommerce.sales

    WHERE "Customer ID" IS NOT NULL

    GROUP BY
        "Country",
        "Customer ID"
),

country_summary AS (
    SELECT
        country,

        COUNT(*) AS total_customers,

        COUNT(*) FILTER (
            WHERE total_orders > 1
        ) AS repeat_customers,

        SUM(customer_revenue) AS total_revenue

    FROM customer_country_orders

    GROUP BY country
)

SELECT
    country,
    total_customers,
    repeat_customers,

    ROUND(
        repeat_customers::numeric
        / NULLIF(total_customers, 0) * 100,
        2
    ) AS repeat_customer_rate,

    ROUND(total_revenue::numeric, 2)
        AS total_revenue,

    ROUND(
        (total_revenue / NULLIF(total_customers, 0))::numeric,
        2
    ) AS revenue_per_customer

FROM country_summary

ORDER BY repeat_customer_rate DESC;
