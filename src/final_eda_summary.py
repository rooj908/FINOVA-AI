
import pandas as pd

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

total_transactions = 0
normal_transactions = 0
fraud_transactions = 0
fraud_amount = 0

type_summary = pd.DataFrame()

# Read dataset in chunks to save RAM
for chunk in pd.read_csv(file_path, chunksize=100_000):

    total_transactions += len(chunk)

    normal_transactions += (chunk["isFraud"] == 0).sum()

    fraud_transactions += (chunk["isFraud"] == 1).sum()

    fraud_amount += chunk.loc[
        chunk["isFraud"] == 1, "amount"
    ].sum()

    chunk_summary = (
        chunk.groupby(["type", "isFraud"])
        .size()
        .unstack(fill_value=0)
    )

    type_summary = type_summary.add(
        chunk_summary,
        fill_value=0
    )

# Calculate overall fraud rate
fraud_rate = (
    fraud_transactions / total_transactions
) * 100

# Prepare transaction type summary
type_summary = type_summary.reindex(
    columns=[0, 1],
    fill_value=0
)

type_summary.columns = ["Normal", "Fraud"]

type_summary["Total"] = (
    type_summary["Normal"] + type_summary["Fraud"]
)

type_summary["Fraud Rate (%)"] = (
    type_summary["Fraud"] /
    type_summary["Total"] * 100
).round(3)

# Final EDA Summary
print("\n" + "=" * 55)
print("FINOVA AI | FINAL EDA SUMMARY")
print("=" * 55)

print("Total Transactions:", total_transactions)
print("Normal Transactions:", normal_transactions)
print("Fraud Transactions:", fraud_transactions)
print("Fraud Rate (%):", round(fraud_rate, 3))
print("Total Fraud Amount:", round(fraud_amount, 2))

print("\nFRAUD ANALYSIS BY TRANSACTION TYPE")
print(type_summary.round(3))

# Key Business Insights
print("\nKEY BUSINESS INSIGHTS")

print("1. Fraud transactions represent a very small portion of all transactions.")
print("2. CASH_OUT and TRANSFER contain the fraud labels in this dataset.")
print("3. CASH_OUT has the highest fraud count.")
print("4. TRANSFER has a higher overall fraud rate than CASH_OUT.")
print("5. High-value CASH_OUT transactions show a particularly high fraud rate.")
print("6. Fraud activity appears throughout the simulation timeline.")

print("\nTASK 12 COMPLETED")
print("FINOVA AI | EDA PHASE COMPLETED")
