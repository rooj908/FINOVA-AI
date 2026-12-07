
import pandas as pd
import os

# FINOVA AI - ML DATASET PREPARATION

input_file = "data/raw/PS_20174392719_1491204439457_log.csv"
output_file = "data/processed/ml_sample.csv"

columns = [
    "step",
    "type",
    "amount",
    "oldbalanceOrg",
    "newbalanceOrig",
    "oldbalanceDest",
    "newbalanceDest",
    "isFraud"
]

os.makedirs("data/processed", exist_ok=True)

if os.path.exists(output_file):
    os.remove(output_file)

total_rows = 0
fraud_rows = 0
normal_rows = 0

for chunk_no, chunk in enumerate(
    pd.read_csv(input_file, chunksize=100000)
):

    chunk = chunk[columns]

    # Keep all fraud records
    fraud = chunk[chunk["isFraud"] == 1]

    # Sample 10% normal records
    normal = chunk[chunk["isFraud"] == 0].sample(
        frac=0.10,
        random_state=42 + chunk_no
    )

    selected = pd.concat([fraud, normal])

    selected.to_csv(
        output_file,
        mode="a",
        header=(chunk_no == 0),
        index=False
    )

    total_rows += len(selected)
    fraud_rows += len(fraud)
    normal_rows += len(normal)

    print(f"Chunk {chunk_no + 1} processed")

print("\nFINOVA AI ML DATASET READY")
print("Total rows:", total_rows)
print("Fraud rows:", fraud_rows)
print("Normal rows:", normal_rows)
print("Saved:", output_file)
