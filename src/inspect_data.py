"""
FINOVA AI - Stage 1: memory-safe dataset inspection.

Place the PaySim CSV in data/raw/ and run:
    py src/inspect_data.py

The script scans the CSV in chunks so it does not load the full dataset
into memory. It prints column names, data types, sample rows, row count,
missing-value counts, duplicate count, and fraud-label counts when present.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
CHUNK_SIZE = 100_000


def find_csv() -> Path:
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            f"No CSV file found in: {RAW_DIR}\n"
            "Place your PaySim CSV file inside data/raw/ and run again."
        )
    if len(csv_files) > 1:
        print("More than one CSV found. Using:", csv_files[0].name)
        print("If this is not your PaySim file, keep only the correct CSV in data/raw/.")
    return csv_files[0]


def main() -> None:
    csv_path = find_csv()
    print("=" * 65)
    print("FINOVA AI | DATA UNDERSTANDING")
    print("=" * 65)
    print(f"Dataset: {csv_path.name}")
    print(f"Chunk size: {CHUNK_SIZE:,} rows")

    # Read a small sample first. This is safe for a low-memory computer.
    sample = pd.read_csv(csv_path, nrows=10)
    print("\n1) FIRST 10 ROWS")
    print(sample.to_string(index=False))

    print("\n2) COLUMN NAMES")
    for col in sample.columns:
        print(f"- {col}")

    print("\n3) SAMPLE DATA TYPES")
    print(sample.dtypes.to_string())

    total_rows = 0
    missing_counts = None
    duplicate_count = 0
    fraud_counts = {}
    first_chunk = True

    print("\n4) SCANNING FULL FILE IN CHUNKS...")
    for chunk in pd.read_csv(csv_path, chunksize=CHUNK_SIZE):
        total_rows += len(chunk)

        chunk_missing = chunk.isna().sum()
        if missing_counts is None:
            missing_counts = chunk_missing
        else:
            missing_counts = missing_counts.add(chunk_missing, fill_value=0)

        duplicate_count += int(chunk.duplicated().sum())

        if "isFraud" in chunk.columns:
            counts = chunk["isFraud"].value_counts(dropna=False).to_dict()
            for label, count in counts.items():
                fraud_counts[label] = fraud_counts.get(label, 0) + int(count)

        if first_chunk:
            print(f"Columns found: {len(chunk.columns)}")
            first_chunk = False

    print(f"\n5) TOTAL ROWS: {total_rows:,}")
    print(f"6) TOTAL COLUMNS: {len(sample.columns)}")

    print("\n7) MISSING VALUES")
    if missing_counts is None:
        print("No data rows found.")
    else:
        print(missing_counts.astype("int64").to_string())

    print(f"\n8) DUPLICATE ROWS: {duplicate_count:,}")

    print("\n9) FRAUD LABEL COUNTS")
    if fraud_counts:
        for label, count in sorted(fraud_counts.items(), key=lambda item: str(item[0])):
            print(f"isFraud = {label}: {count:,}")
    else:
        print("Column 'isFraud' was not found.")

    print("\nInspection complete. No source data was changed.")


if __name__ == "__main__":
    main()
