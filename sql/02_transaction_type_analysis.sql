-- TRANSACTION TYPE ANALYSIS

SELECT
    type,

    COUNT(*) AS total_transactions,

    SUM(CASE
        WHEN isFraud = 0 THEN 1
        ELSE 0
    END) AS normal_transactions,

    SUM(CASE
        WHEN isFraud = 1 THEN 1
        ELSE 0
    END) AS fraud_transactions

FROM raw.transactions

GROUP BY type

ORDER BY fraud_transactions DESC;