
-- 5. Average Order Value (AOV)

WITH invoice_revenue AS (
    SELECT
        "Invoice",
        SUM("Revenue") AS invoice_total
    FROM ecommerce.sales
    GROUP BY "Invoice"
)

SELECT
    COUNT(*) AS total_invoices,
    ROUND(AVG(invoice_total)::numeric, 2) AS average_order_value,
    ROUND(MAX(invoice_total)::numeric, 2) AS highest_order_value,
    ROUND(MIN(invoice_total)::numeric, 2) AS lowest_order_value
FROM invoice_revenue;
