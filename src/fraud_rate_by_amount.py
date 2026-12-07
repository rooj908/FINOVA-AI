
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

total_counts = pd.Series(dtype="int64")
fraud_counts = pd.Series(dtype="int64")

for chunk in pd.read_csv(file_path, chunksize=100_000):

    chunk["amount_range"] = pd.cut(
        chunk["amount"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    chunk_total = chunk["amount_range"].value_counts(sort=False)

    chunk_fraud = (
        chunk[chunk["isFraud"] == 1]["amount_range"]
        .value_counts(sort=False)
    )

    total_counts = total_counts.add(chunk_total, fill_value=0)
    fraud_counts = fraud_counts.add(chunk_fraud, fill_value=0)

total_counts = total_counts.reindex(labels, fill_value=0)
fraud_counts = fraud_counts.reindex(labels, fill_value=0)

result = pd.DataFrame({
    "total_transactions": total_counts,
    "fraud_transactions": fraud_counts
})

result["fraud_rate_percentage"] = (
    result["fraud_transactions"]
    / result["total_transactions"] * 100
)

print("\nFRAUD RATE BY AMOUNT RANGE")
print(result.round(3))

result["fraud_rate_percentage"].plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Fraud Rate by Transaction Amount Range")
plt.xlabel("Transaction Amount Range")
plt.ylabel("Fraud Rate (%)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

print("\nFRAUD RATE ANALYSIS COMPLETED")
