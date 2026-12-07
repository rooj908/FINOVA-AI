-- FRAUD RATE BY TRANSACTION TYPE

SELECT
    type,

    COUNT(*) AS total_transactions,

    SUM(CASE
        WHEN isFraud = 1 THEN 1
        ELSE 0
    END) AS fraud_transactions,

    CAST(
        SUM(CASE WHEN isFraud = 1 THEN 1.0 ELSE 0 END)
        * 100.0 / COUNT(*)
        AS DECIMAL(10,3)
    ) AS fraud_rate_percentage

FROM raw.transactions

GROUP BY type

ORDER BY fraud_rate_percentage DESC;