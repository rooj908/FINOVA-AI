import joblib
import pandas as pd

print("Loading saved model...")

model = joblib.load("data/processed/fraud_detection_model.pkl")

print("Model loaded successfully!")

sample = pd.DataFrame([{
    "step": 100,
    "amount": 500000,
    "oldbalanceOrg": 500000,
    "newbalanceOrig": 0,
    "oldbalanceDest": 0,
    "newbalanceDest": 500000,
    "type_CASH_IN": 0,
    "type_CASH_OUT": 0,
    "type_DEBIT": 0,
    "type_PAYMENT": 0,
    "type_TRANSFER": 1
}])

print("\nPredicting transaction...")

prediction = model.predict(sample)
probabilities = model.predict_proba(sample)

if prediction[0] == 1:
    print("Prediction: FRAUD")
else:
    print("Prediction: NORMAL")

print("\nPrediction Probabilities:")
print(f"Normal: {probabilities[0][0] * 100:.2f}%")
print(f"Fraud: {probabilities[0][1] * 100:.2f}%")

print("\nPrediction completed!")
