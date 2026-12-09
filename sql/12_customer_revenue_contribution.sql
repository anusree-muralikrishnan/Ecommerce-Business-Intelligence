
-- 12. Customer Revenue Contribution Analysis

WITH customer_revenue AS (
    SELECT
        "Customer ID",
        SUM("Revenue") AS total_revenue
    FROM ecommerce.sales
    WHERE "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
),

overall_revenue AS (
    SELECT SUM("Revenue") AS total_revenue
    FROM ecommerce.sales
)

SELECT
    c."Customer ID",

    ROUND(c.total_revenue::numeric, 2) AS customer_revenue,

    ROUND(
        (c.total_revenue / NULLIF(o.total_revenue, 0) * 100)::numeric,
        2
    ) AS revenue_contribution_percentage

FROM customer_revenue c
CROSS JOIN overall_revenue o
ORDER BY c.total_revenue DESC
LIMIT 30;

