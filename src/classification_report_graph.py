import joblib
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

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

print("Loading saved model...")

model = joblib.load("data/processed/fraud_detection_model.pkl")

print("Generating predictions...")

y_pred = model.predict(X_test)

report = classification_report(
    y_test,
    y_pred,
    output_dict=True
)

metrics = pd.DataFrame({
    "Metric": ["Precision", "Recall", "F1-Score"],
    "Normal": [
        report["0"]["precision"],
        report["0"]["recall"],
        report["0"]["f1-score"]
    ],
    "Fraud": [
        report["1"]["precision"],
        report["1"]["recall"],
        report["1"]["f1-score"]
    ]
})

print("\nClassification Report:")
print(metrics.round(4))

metrics.set_index("Metric").plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("FINOVA AI - Classification Report")
plt.ylabel("Score")
plt.ylim(0, 1.05)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "data/processed/classification_report.png",
    dpi=300
)

print("\nClassification report graph saved successfully!")

plt.show()
