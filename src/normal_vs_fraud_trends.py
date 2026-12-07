
import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

trend_data = pd.DataFrame()

for chunk in pd.read_csv(file_path, chunksize=100_000):

    chunk_summary = (
        chunk.groupby(["step", "isFraud"])
        .size()
        .unstack(fill_value=0)
    )

    trend_data = trend_data.add(
        chunk_summary,
        fill_value=0
    )

trend_data = trend_data.reindex(
    columns=[0, 1],
    fill_value=0
).fillna(0)

trend_data.columns = [
    "Normal Transactions",
    "Fraud Transactions"
]

trend_data = trend_data.sort_index()

print("\nNORMAL VS FRAUD TREND SUMMARY")
print(trend_data.describe().round(2))

fig, axes = plt.subplots(2, 1, figsize=(12, 8))

trend_data["Normal Transactions"].plot(
    ax=axes[0],
    color="blue"
)

axes[0].set_title("Normal Transactions Over Time")
axes[0].set_xlabel("Simulation Step (Hour)")
axes[0].set_ylabel("Normal Transactions")
axes[0].grid(True)

trend_data["Fraud Transactions"].plot(
    ax=axes[1],
    color="red"
)

axes[1].set_title("Fraud Transactions Over Time")
axes[1].set_xlabel("Simulation Step (Hour)")
axes[1].set_ylabel("Fraud Transactions")
axes[1].grid(True)

plt.tight_layout()
plt.show()

print("\nTASK 11 COMPLETED")
