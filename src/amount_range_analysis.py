
import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

# Store results in a DataFrame
amount_counts = pd.DataFrame()

# Define transaction amount ranges
bins = [0, 1000, 10000, 100000, 1000000, 10000000, float("inf")]

labels = [
    "0-1K",
    "1K-10K",
    "10K-100K",
    "100K-1M",
    "1M-10M",
    "Above 10M"
]

# Read dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Divide transaction amounts into ranges
    chunk["amount_range"] = pd.cut(
        chunk["amount"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    # Count transactions by fraud status and amount range
    chunk_counts = (
        chunk.groupby(
            ["isFraud", "amount_range"],
            observed=False
        )
        .size()
        .unstack(fill_value=0)
    )

    # Add current chunk results
    amount_counts = amount_counts.add(
        chunk_counts,
        fill_value=0
    )

# Arrange final table
amount_counts = amount_counts.reindex(
    index=[0, 1],
    columns=labels,
    fill_value=0
).astype(int)

amount_counts.index = ["Normal", "Fraud"]

# Display results
print("\nTRANSACTION AMOUNT RANGE ANALYSIS")
print(amount_counts)

# Create comparison chart
amount_counts.T.plot(
    kind="bar",
    figsize=(11, 6)
)

plt.title("Normal vs Fraud Transactions by Amount Range")
plt.xlabel("Transaction Amount Range")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=30)
plt.legend(title="Transaction Status")
plt.tight_layout()
plt.show()

print("\nAMOUNT RANGE ANALYSIS COMPLETED")
