
import pandas as pd
import matplotlib.pyplot as plt

# Dataset path
file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

# Store fraud amount analysis
fraud_amount = pd.DataFrame()

# Read dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Select only fraudulent transactions
    fraud_data = chunk[chunk["isFraud"] == 1]

    # Analyze fraud amount by transaction type
    chunk_summary = fraud_data.groupby("type").agg(
        fraud_count=("amount", "count"),
        total_fraud_amount=("amount", "sum"),
        max_fraud_amount=("amount", "max")
    )

    # Combine results from different chunks
    if fraud_amount.empty:
        fraud_amount = chunk_summary
    else:
        fraud_amount["fraud_count"] = (
            fraud_amount["fraud_count"]
            .add(chunk_summary["fraud_count"], fill_value=0)
        )

        fraud_amount["total_fraud_amount"] = (
            fraud_amount["total_fraud_amount"]
            .add(chunk_summary["total_fraud_amount"], fill_value=0)
        )

        fraud_amount["max_fraud_amount"] = pd.concat(
            [fraud_amount["max_fraud_amount"],
             chunk_summary["max_fraud_amount"]],
            axis=1
        ).max(axis=1)

# Calculate average fraud amount
fraud_amount["average_fraud_amount"] = (
    fraud_amount["total_fraud_amount"]
    / fraud_amount["fraud_count"]
)

# Display results
print("\nFRAUD AMOUNT ANALYSIS")
print(fraud_amount.round(2))

# Create chart
fraud_amount["total_fraud_amount"].sort_values(
    ascending=False
).plot(kind="bar", figsize=(9, 5))

plt.title("Total Fraud Amount by Transaction Type")
plt.xlabel("Transaction Type")
plt.ylabel("Total Fraud Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
