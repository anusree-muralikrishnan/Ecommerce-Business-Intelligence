
WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC(
            'month',
            "InvoiceDate"::timestamp
        ) AS month,

        SUM("Revenue") AS revenue

    FROM ecommerce.sales

    GROUP BY 1
),

revenue_comparison AS (
    SELECT
        month,
        revenue,

        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_month_revenue

    FROM monthly_revenue
)

SELECT
    TO_CHAR(month, 'YYYY-MM') AS month,

    ROUND(revenue::numeric, 2)
        AS monthly_revenue,

    ROUND(previous_month_revenue::numeric, 2)
        AS previous_month_revenue,

    ROUND(
        (revenue - previous_month_revenue)::numeric,
        2
    ) AS revenue_change,

    ROUND(
        (
            (revenue - previous_month_revenue)
            / NULLIF(previous_month_revenue, 0)
        * 100)::numeric,
        2
    ) AS growth_percentage

FROM revenue_comparison

ORDER BY month;
