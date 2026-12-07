-- Staging table mein CSV import

BULK INSERT raw.transactions_staging
FROM 'C:\Users\Hp\Downloads\FINOVA_AI_starter\FINOVA_AI\data\raw\PS_20174392719_1491204439457_log.csv'
WITH
(
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    FIELDQUOTE = '"',
    ROWTERMINATOR = '0x0a',
    CODEPAGE = '65001',
    BATCHSIZE = 100000,
    TABLOCK
);
GO

SELECT COUNT(*) AS total_records
FROM raw.transactions_staging;

-- Data conversion

SELECT
    TRY_CONVERT(DECIMAL(19,2), '379856.23') AS normal_number,
    TRY_CONVERT(DECIMAL(19,2), '1.916920493E7') AS scientific_number;

-- Conversion test

SELECT
    TRY_CONVERT(
        DECIMAL(19,2),
        TRY_CONVERT(FLOAT, '1.916920493E7')
    ) AS converted_value;

-- Final table mein data insert

INSERT INTO raw.transactions
(
    step,
    type,
    amount,
    nameOrig,
    oldbalanceOrg,
    newbalanceOrig,
    nameDest,
    oldbalanceDest,
    newbalanceDest,
    isFraud,
    isFlaggedFraud
)
SELECT
    TRY_CONVERT(INT, step),
    type,
    TRY_CONVERT(DECIMAL(19,2), TRY_CONVERT(FLOAT, amount)),
    nameOrig,
    TRY_CONVERT(DECIMAL(19,2), TRY_CONVERT(FLOAT, oldbalanceOrg)),
    TRY_CONVERT(DECIMAL(19,2), TRY_CONVERT(FLOAT, newbalanceOrig)),
    nameDest,
    TRY_CONVERT(DECIMAL(19,2), TRY_CONVERT(FLOAT, oldbalanceDest)),
    TRY_CONVERT(DECIMAL(19,2), TRY_CONVERT(FLOAT, newbalanceDest)),
    TRY_CONVERT(BIT, isFraud),
    TRY_CONVERT(BIT, isFlaggedFraud)
FROM raw.transactions_staging;
GO

-- Data validation

SELECT
    COUNT(*) AS total_records,

    SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END) AS null_amount,

    SUM(CASE WHEN oldbalanceOrg IS NULL THEN 1 ELSE 0 END) AS null_oldbalanceOrg,

    SUM(CASE WHEN newbalanceOrig IS NULL THEN 1 ELSE 0 END) AS null_newbalanceOrig,

    SUM(CASE WHEN oldbalanceDest IS NULL THEN 1 ELSE 0 END) AS null_oldbalanceDest,

    SUM(CASE WHEN newbalanceDest IS NULL THEN 1 ELSE 0 END) AS null_newbalanceDest,

    SUM(CASE WHEN isFraud IS NULL THEN 1 ELSE 0 END) AS null_isFraud

FROM raw.transactions;

-- Fraud vs Normal Transactions

SELECT
    isFraud,
    COUNT(*) AS total_transactions,
    CAST(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM raw.transactions)
        AS DECIMAL(10,3)
    ) AS percentage
FROM raw.transactions
GROUP BY isFraud;