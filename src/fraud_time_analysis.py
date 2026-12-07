
import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

step_counts = pd.DataFrame()

for chunk in pd.read_csv(file_path, chunksize=100_000):

    chunk_summary = (
        chunk.groupby(["step", "isFraud"])
        .size()
        .unstack(fill_value=0)
    )

    step_counts = step_counts.add(
        chunk_summary,
        fill_value=0
    )

step_counts = step_counts.reindex(
    columns=[0, 1],
    fill_value=0
).fillna(0)

step_counts.columns = ["normal_transactions", "fraud_transactions"]

step_counts["total_transactions"] = (
    step_counts["normal_transactions"]
    + step_counts["fraud_transactions"]
)

step_counts["fraud_rate"] = (
    step_counts["fraud_transactions"]
    / step_counts["total_transactions"] * 100
)

print("\nTOP 10 STEPS WITH HIGHEST FRAUD COUNT")

print(
    step_counts.sort_values(
        "fraud_transactions",
        ascending=False
    ).head(10).round(3)
)

step_counts["fraud_transactions"].plot(
    figsize=(12, 5),
    kind="line"
)

plt.title("Fraud Transactions Over Time")
plt.xlabel("Simulation Step (Hour)")
plt.ylabel("Number of Fraud Transactions")
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nTASK 10 COMPLETED")

