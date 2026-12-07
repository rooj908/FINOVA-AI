import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

print("=" * 55)
print("          FINOVA AI - FINAL MODEL REPORT")
print("=" * 55)

df = pd.read_csv("data/processed/ml_sample.csv")

X = df.drop("isFraud", axis=1)
y = df["isFraud"]

X = pd.get_dummies(X, columns=["type"], dtype=int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

model = joblib.load("data/processed/fraud_detection_model.pkl")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

cm = confusion_matrix(y_test, y_pred)

report = f"""
FINOVA AI - FINAL MODEL EVALUATION REPORT
==========================================

Model: Random Forest Classifier
Dataset: PaySim Synthetic Transactions
Test Size: 20%

MODEL PERFORMANCE
-----------------
Accuracy:  {accuracy * 100:.2f}%
Precision: {precision * 100:.2f}%
Recall:    {recall * 100:.2f}%
F1 Score:  {f1 * 100:.2f}%

CONFUSION MATRIX
----------------
{cm}

DETAILED CLASSIFICATION REPORT
------------------------------
{classification_report(y_test, y_pred)}

IMPORTANT NOTE
--------------
Results are based on an artificially sampled dataset.
They should not be treated as real-world production
performance or natural-prevalence fraud estimates.
"""

print(report)

with open(
    "data/processed/final_model_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print("Final model report saved successfully!")
