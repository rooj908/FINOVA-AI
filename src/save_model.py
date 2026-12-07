import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

print("Loading dataset...")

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

print("Training Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

model.fit(X_train, y_train)

print("Saving model...")

joblib.dump(model, "data/processed/fraud_detection_model.pkl")

print("Model saved successfully!")