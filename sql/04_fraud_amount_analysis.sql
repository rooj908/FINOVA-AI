-- FRAUD TRANSACTION AMOUNT ANALYSIS

SELECT
    isFraud,

    COUNT(*) AS total_transactions,

    CAST(
        AVG(amount) AS DECIMAL(19,2)
    ) AS average_amount,

    CAST(
        MIN(amount) AS DECIMAL(19,2)
    ) AS minimum_amount,

    CAST(
        MAX(amount) AS DECIMAL(19,2)
    ) AS maximum_amount,

    CAST(
        SUM(amount) AS DECIMAL(19,2)
    ) AS total_amount

FROM raw.transactions

GROUP BY isFraud

ORDER BY isFraud;