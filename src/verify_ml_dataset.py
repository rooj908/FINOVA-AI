import pandas as pd

file_path = "data/processed/ml_sample.csv"

print("=" * 45)
print("FINOVA AI | ML DATASET VERIFICATION")
print("=" * 45)

df = pd.read_csv(file_path)

print("\nDATASET SHAPE")
print(df.shape)

print("\nFIRST 5 RECORDS")
print(df.head())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nFRAUD DISTRIBUTION")
print(df["isFraud"].value_counts())

print("\nDATA TYPES")
print(df.dtypes)

print("\nVERIFICATION COMPLETED")