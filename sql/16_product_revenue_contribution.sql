
WITH product_revenue AS (
    SELECT
        "StockCode" AS product_code,
        MAX("Description") AS product_name,
        SUM("Revenue") AS total_revenue,
        SUM("Quantity") AS units_sold

    FROM ecommerce.sales

    GROUP BY "StockCode"
),

ranked_products AS (
    SELECT
        *,
        RANK() OVER (
            ORDER BY total_revenue DESC
        ) AS revenue_rank,

        SUM(total_revenue) OVER () AS overall_revenue

    FROM product_revenue
)

SELECT
    product_code,
    product_name,
    units_sold,

    ROUND(total_revenue::numeric, 2)
        AS total_revenue,

    revenue_rank,

    ROUND(
        (total_revenue / overall_revenue * 100)::numeric,
        2
    ) AS revenue_contribution_percentage

FROM ranked_products

ORDER BY revenue_rank
LIMIT 20;
