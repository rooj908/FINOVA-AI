-- FRAUD ACCOUNT TYPE ANALYSIS

SELECT
    type,
    COUNT(*) AS total_fraud_transactions,
    COUNT(DISTINCT nameOrig) AS unique_origin_accounts,
    COUNT(DISTINCT nameDest) AS unique_destination_accounts

FROM raw.transactions

WHERE isFraud = 1

GROUP BY type

ORDER BY total_fraud_transactions DESC;