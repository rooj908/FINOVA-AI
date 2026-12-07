-- FRAUD TRANSACTIONS BY SIMULATION STEP

SELECT
    step,

    COUNT(*) AS fraud_transactions,

    CAST(
        SUM(amount) AS DECIMAL(19,2)
    ) AS total_fraud_amount,

    CAST(
        AVG(amount) AS DECIMAL(19,2)
    ) AS average_fraud_amount

FROM raw.transactions

WHERE isFraud = 1

GROUP BY step

ORDER BY fraud_transactions DESC;