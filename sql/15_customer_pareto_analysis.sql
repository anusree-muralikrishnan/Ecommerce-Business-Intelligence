
WITH customer_revenue AS (
    SELECT
        "Customer ID" AS customer_id,
        SUM("Revenue") AS total_revenue
    FROM ecommerce.sales
    WHERE "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
),

ranked_customers AS (
    SELECT
        customer_id,
        total_revenue,

        ROW_NUMBER() OVER (
            ORDER BY total_revenue DESC
        ) AS customer_rank,

        SUM(total_revenue) OVER (
            ORDER BY total_revenue DESC
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) AS cumulative_revenue,

        SUM(total_revenue) OVER () AS overall_revenue,

        COUNT(*) OVER () AS total_customers

    FROM customer_revenue
)

SELECT
    customer_id,
    ROUND(total_revenue::numeric, 2) AS customer_revenue,
    customer_rank,

    ROUND(cumulative_revenue::numeric, 2)
        AS cumulative_revenue,

    ROUND(
        (cumulative_revenue / overall_revenue * 100)::numeric,
        2
    ) AS cumulative_revenue_percentage,

    ROUND(
        (customer_rank::numeric / total_customers * 100),
        2
    ) AS customer_percentage

FROM ranked_customers

ORDER BY customer_rank;
