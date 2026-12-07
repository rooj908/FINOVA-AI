import joblib
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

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

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Normal", "Fraud"]
)

display.plot(cmap="Blues", values_format="d")

plt.title("FINOVA AI - Confusion Matrix")
plt.tight_layout()

plt.savefig(
    "data/processed/confusion_matrix.png",
    dpi=300
)

print("\nConfusion matrix graph saved successfully!")

plt.show()
