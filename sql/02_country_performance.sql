
-- 2. Country-wise Business Performance

SELECT
    "Country",
    ROUND(SUM("Revenue")::numeric, 2) AS total_revenue,
    COUNT(DISTINCT "Invoice") AS total_invoices,
    COUNT(DISTINCT "Customer ID") AS unique_customers,
    SUM("Quantity") AS units_sold
FROM ecommerce.sales
GROUP BY "Country"
ORDER BY total_revenue DESC;
