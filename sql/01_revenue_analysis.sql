
-- 1. Monthly Revenue Analysis

SELECT
    DATE_TRUNC('month', "InvoiceDate"::timestamp)::date AS sales_month,
    ROUND(SUM("Revenue")::numeric, 2) AS gross_revenue,
    COUNT(DISTINCT "Invoice") AS total_invoices,
    SUM("Quantity") AS units_sold
FROM ecommerce.sales
GROUP BY sales_month
ORDER BY sales_month;
