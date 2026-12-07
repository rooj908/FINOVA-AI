-- TOP 10 HIGHEST FRAUD TRANSACTIONS

SELECT TOP 10
    step,
    type,
    amount,
    nameOrig,
    nameDest

FROM raw.transactions

WHERE isFraud = 1

ORDER BY amount DESC;