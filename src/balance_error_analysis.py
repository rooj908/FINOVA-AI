
import pandas as pd

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

summary_parts = []

for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Calculate sender balance difference
    chunk["sender_error"] = (
        chunk["oldbalanceOrg"]
        - chunk["newbalanceOrig"]
        - chunk["amount"]
    )

    # Calculate receiver balance difference
    chunk["receiver_error"] = (
        chunk["newbalanceDest"]
        - chunk["oldbalanceDest"]
        - chunk["amount"]
    )

    # Absolute differences
    chunk["sender_abs_error"] = chunk["sender_error"].abs()
    chunk["receiver_abs_error"] = chunk["receiver_error"].abs()

    # Group by fraud status
    chunk_summary = chunk.groupby("isFraud").agg(
        transaction_count=("amount", "size"),
        sender_error_sum=("sender_abs_error", "sum"),
        receiver_error_sum=("receiver_abs_error", "sum"),
        sender_error_max=("sender_abs_error", "max"),
        receiver_error_max=("receiver_abs_error", "max")
    )

    summary_parts.append(chunk_summary)

# Combine chunk results
final_summary = (
    pd.concat(summary_parts)
    .groupby(level=0)
    .agg({
        "transaction_count": "sum",
        "sender_error_sum": "sum",
        "receiver_error_sum": "sum",
        "sender_error_max": "max",
        "receiver_error_max": "max"
    })
)

# Calculate average absolute errors
final_summary["avg_sender_error"] = (
    final_summary["sender_error_sum"]
    / final_summary["transaction_count"]
)

final_summary["avg_receiver_error"] = (
    final_summary["receiver_error_sum"]
    / final_summary["transaction_count"]
)

print("\nBALANCE ERROR ANALYSIS")

print(
    final_summary[
        [
            "transaction_count",
            "avg_sender_error",
            "avg_receiver_error",
            "sender_error_max",
            "receiver_error_max"
        ]
    ].round(2)
)

print("\nFINOVA AI BALANCE ERROR ANALYSIS COMPLETED")
