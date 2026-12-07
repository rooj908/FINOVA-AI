-- FINAL FINOVA AI FRAUD SUMMARY REPORT

SELECT
    type AS transaction_type,

    COUNT(*) AS total_transactions,

    SUM(CASE
        WHEN isFraud = 1 THEN 1
        ELSE 0
    END) AS fraud_transactions,

    SUM(CASE
        WHEN isFraud = 0 THEN 1
        ELSE 0
    END) AS normal_transactions,

    CAST(
        SUM(CASE WHEN isFraud = 1 THEN 1.0 ELSE 0 END)
        * 100.0 / COUNT(*)
        AS DECIMAL(10,3)
    ) AS fraud_rate_percentage,

    SUM(CASE
        WHEN isFraud = 1 THEN amount
        ELSE 0
    END) AS total_fraud_amount

FROM raw.transactions

GROUP BY type

ORDER BY fraud_transactions DESC;