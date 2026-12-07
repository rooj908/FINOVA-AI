
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("data/processed/ml_sample.csv")

# Separate features and target
X = df.drop("isFraud", axis=1)
y = df["isFraud"]

# One-Hot Encoding
X = pd.get_dummies(X, columns=["type"], dtype=int)

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create Random Forest Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

# Train Model
print("FINOVA AI | MODEL TRAINING STARTED")

model.fit(X_train, y_train)

print("\nMODEL TRAINING COMPLETED!")
print("Model:", model)


# Make predictions
y_pred = model.predict(X_test)

print("\nFIRST 20 ACTUAL VALUES")
print(y_test.head(20).tolist())

print("\nFIRST 20 PREDICTED VALUES")
print(y_pred[:20].tolist())

print("\nPREDICTIONS COMPLETED")


from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

print("\nFINOVA AI | MODEL EVALUATION")

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)

print("\nAccuracy:", round(accuracy * 100, 2), "%")
print("Precision:", round(precision * 100, 2), "%")
print("Recall:", round(recall * 100, 2), "%")
print("F1 Score:", round(f1 * 100, 2), "%")

print("\nCLASSIFICATION REPORT")
print(classification_report(y_test, y_pred, zero_division=0))

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

print("\nCONFUSION MATRIX")
print(cm)

tn, fp, fn, tp = cm.ravel()

print("\nTRUE NEGATIVE:", tn)
print("FALSE POSITIVE:", fp)
print("FALSE NEGATIVE:", fn)
print("TRUE POSITIVE:", tp)


# Feature Importance Analysis

importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFINOVA AI | FEATURE IMPORTANCE")

print(importance.to_string(index=False))
