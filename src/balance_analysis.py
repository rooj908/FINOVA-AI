
import pandas as pd

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

summary_parts = []

# Read dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Calculate balance changes
    chunk["sender_balance_change"] = (
        chunk["oldbalanceOrg"] - chunk["newbalanceOrig"]
    )

    chunk["receiver_balance_change"] = (
        chunk["newbalanceDest"] - chunk["oldbalanceDest"]
    )

    # Group by fraud status
    chunk_summary = chunk.groupby("isFraud").agg(
        transaction_count=("amount", "size"),
        amount_sum=("amount", "sum"),
        sender_old_sum=("oldbalanceOrg", "sum"),
        sender_new_sum=("newbalanceOrig", "sum"),
        receiver_old_sum=("oldbalanceDest", "sum"),
        receiver_new_sum=("newbalanceDest", "sum"),
        sender_change_sum=("sender_balance_change", "sum"),
        receiver_change_sum=("receiver_balance_change", "sum")
    )

    summary_parts.append(chunk_summary)

# Combine all chunk summaries
final_summary = pd.concat(summary_parts).groupby(level=0).sum()

# Calculate averages
for column in [
    "amount",
    "sender_old",
    "sender_new",
    "receiver_old",
    "receiver_new",
    "sender_change",
    "receiver_change"
]:
    final_summary[f"avg_{column}"] = (
        final_summary[f"{column}_sum"]
        / final_summary["transaction_count"]
    )

# Display selected results
print("\nBALANCE ANALYSIS BY FRAUD STATUS")

print(
    final_summary[
        [
            "transaction_count",
            "avg_amount",
            "avg_sender_old",
            "avg_sender_new",
            "avg_receiver_old",
            "avg_receiver_new",
            "avg_sender_change",
            "avg_receiver_change"
        ]
    ].round(2)
)

print("\nFINOVA AI BALANCE ANALYSIS COMPLETED")
