
-- 6. Monthly Order Trends

SELECT
    DATE_TRUNC('month', "InvoiceDate"::timestamp)::date AS sales_month,
    COUNT(DISTINCT "Invoice") AS total_orders,
    COUNT(DISTINCT "Customer ID") AS unique_customers,
    SUM("Quantity") AS units_sold,
    ROUND(SUM("Revenue")::numeric, 2) AS total_revenue
FROM ecommerce.sales
GROUP BY sales_month
ORDER BY sales_month;
