
import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

bins = [0, 1000, 10000, 100000, 1000000, 10000000, float("inf")]

labels = [
    "0-1K",
    "1K-10K",
    "10K-100K",
    "100K-1M",
    "1M-10M",
    "Above 10M"
]

fraud_counts = pd.DataFrame()

for chunk in pd.read_csv(file_path, chunksize=100_000):

    chunk["amount_range"] = pd.cut(
        chunk["amount"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    chunk_fraud = chunk[chunk["isFraud"] == 1]

    chunk_counts = (
        chunk_fraud
        .groupby(["type", "amount_range"], observed=False)
        .size()
        .unstack(fill_value=0)
    )

    fraud_counts = fraud_counts.add(
        chunk_counts,
        fill_value=0
    )

fraud_counts = fraud_counts.reindex(
    columns=labels,
    fill_value=0
).fillna(0).astype(int)

print("\nFRAUD BY TRANSACTION TYPE AND AMOUNT RANGE")
print(fraud_counts)

fraud_counts.T.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Fraud Transactions by Type and Amount Range")
plt.xlabel("Transaction Amount Range")
plt.ylabel("Number of Fraud Transactions")
plt.xticks(rotation=30)
plt.legend(title="Transaction Type")
plt.tight_layout()
plt.show()

print("\nTASK 08 COMPLETED")
