
import pandas as pd
import matplotlib.pyplot as plt

# Dataset path
file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

# Empty DataFrame
fraud_by_type = pd.DataFrame()

# Read dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Group transactions by type
    chunk_summary = chunk.groupby("type").agg(
        total_transactions=("isFraud", "size"),
        fraud_transactions=("isFraud", "sum")
    )

    # Combine chunk results
    fraud_by_type = fraud_by_type.add(
        chunk_summary,
        fill_value=0
    )

# Convert values into integers
fraud_by_type = fraud_by_type.astype(int)

# Calculate fraud percentage
fraud_by_type["fraud_percentage"] = (
    fraud_by_type["fraud_transactions"]
    / fraud_by_type["total_transactions"]
) * 100

# Display results
print("\nFRAUD ANALYSIS BY TRANSACTION TYPE")
print(fraud_by_type.sort_values(
    "fraud_transactions",
    ascending=False
).round(3))

# Create fraud count chart
fraud_by_type["fraud_transactions"].sort_values(
    ascending=False
).plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Fraud Transactions by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Fraud Transactions")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
