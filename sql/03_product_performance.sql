
-- 3. Top 20 Products by Revenue

SELECT
    "StockCode",
    "Description",
    ROUND(SUM("Revenue")::numeric, 2) AS total_revenue,
    SUM("Quantity") AS units_sold,
    COUNT(DISTINCT "Invoice") AS total_invoices
FROM ecommerce.sales
GROUP BY
    "StockCode",
    "Description"
ORDER BY total_revenue DESC
LIMIT 20;
