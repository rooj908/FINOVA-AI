-- FRAUD BALANCE ANALYSIS

SELECT
    type,
    COUNT(*) AS total_fraud_transactions,

    SUM(oldbalanceOrg) AS total_old_balance_origin,
    SUM(newbalanceOrig) AS total_new_balance_origin,

    SUM(oldbalanceDest) AS total_old_balance_destination,
    SUM(newbalanceDest) AS total_new_balance_destination

FROM raw.transactions

WHERE isFraud = 1

GROUP BY type

ORDER BY total_fraud_transactions DESC;