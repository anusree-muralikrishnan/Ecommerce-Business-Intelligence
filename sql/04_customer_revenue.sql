
-- 4. Top 20 Customers by Revenue

SELECT
    "Customer ID",
    ROUND(SUM("Revenue")::numeric, 2) AS total_revenue,
    COUNT(DISTINCT "Invoice") AS total_orders,
    SUM("Quantity") AS total_units_purchased,
    MIN("InvoiceDate"::timestamp) AS first_purchase,
    MAX("InvoiceDate"::timestamp) AS last_purchase
FROM ecommerce.sales
WHERE "Customer ID" IS NOT NULL
GROUP BY "Customer ID"
ORDER BY total_revenue DESC
LIMIT 20;
