
-- 11. Customer Recency Analysis

WITH customer_activity AS (
    SELECT
        "Customer ID",
        MAX("InvoiceDate"::timestamp) AS last_purchase_date,
        COUNT(DISTINCT "Invoice") AS total_orders,
        SUM("Revenue") AS lifetime_revenue
    FROM ecommerce.sales
    WHERE "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
),

analysis_date AS (
    SELECT MAX("InvoiceDate"::timestamp) AS latest_date
    FROM ecommerce.sales
)

SELECT
    c."Customer ID",
    c.last_purchase_date,
    (a.latest_date::date - c.last_purchase_date::date) AS days_since_last_purchase,
    c.total_orders,
    ROUND(c.lifetime_revenue::numeric, 2) AS lifetime_revenue

FROM customer_activity c
CROSS JOIN analysis_date a
ORDER BY days_since_last_purchase DESC;
