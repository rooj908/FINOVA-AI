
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

total_counts = pd.DataFrame()
fraud_counts = pd.DataFrame()

for chunk in pd.read_csv(file_path, chunksize=100_000):

    chunk["amount_range"] = pd.cut(
        chunk["amount"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    total = (
        chunk.groupby(["type", "amount_range"], observed=False)
        .size()
        .unstack(fill_value=0)
    )

    fraud = (
        chunk[chunk["isFraud"] == 1]
        .groupby(["type", "amount_range"], observed=False)
        .size()
        .unstack(fill_value=0)
    )

    total_counts = total_counts.add(total, fill_value=0)
    fraud_counts = fraud_counts.add(fraud, fill_value=0)

total_counts = total_counts.reindex(
    columns=labels, fill_value=0
).fillna(0)

fraud_counts = fraud_counts.reindex(
    index=total_counts.index,
    columns=labels,
    fill_value=0
).fillna(0)

result = (fraud_counts / total_counts.replace(0, pd.NA)) * 100

print("\nTOTAL TRANSACTIONS:")
print(total_counts.astype(int))

print("\nFRAUD TRANSACTIONS:")
print(fraud_counts.astype(int))

print("\nFRAUD RATE BY TRANSACTION TYPE AND AMOUNT")
print(result.round(3))

result.T.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Fraud Rate by Transaction Type and Amount Range")
plt.xlabel("Transaction Amount Range")
plt.ylabel("Fraud Rate (%)")
plt.xticks(rotation=30)
plt.legend(title="Transaction Type")
plt.tight_layout()
plt.show()