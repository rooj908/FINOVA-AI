-- FRAUD ACCOUNT ANALYSIS

SELECT
    COUNT(*) AS total_fraud_transactions,

    COUNT(DISTINCT nameOrig) AS unique_origin_accounts,

    COUNT(DISTINCT nameDest) AS unique_destination_accounts

FROM raw.transactions

WHERE isFraud = 1;