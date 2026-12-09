
-- 8. Product Sales Summary

SELECT
    "StockCode",
    MAX("Description") AS product_description,
    SUM("Quantity") AS total_units_sold,
    COUNT(DISTINCT "Invoice") AS invoice_count,
    ROUND(SUM("Revenue")::numeric, 2) AS total_revenue,
    ROUND(
        AVG("Price")::numeric,
        2
    ) AS average_unit_price
FROM ecommerce.sales
GROUP BY "StockCode"
ORDER BY total_revenue DESC
LIMIT 30;
