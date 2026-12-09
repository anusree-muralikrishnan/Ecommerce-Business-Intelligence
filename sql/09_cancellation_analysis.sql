
-- 9. Monthly Cancellation Analysis

SELECT
    DATE_TRUNC(
        'month',
        "InvoiceDate"::timestamp
    )::date AS cancellation_month,

    COUNT(DISTINCT "Invoice") AS cancelled_invoices,

    COUNT(*) AS cancelled_records,

    SUM(ABS("Quantity")) AS affected_units,

    ROUND(
        SUM(ABS("Quantity") * "Price")::numeric,
        2
    ) AS cancellation_value

FROM ecommerce.cancelled_transactions

GROUP BY cancellation_month
ORDER BY cancellation_month;
