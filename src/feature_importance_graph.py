
import pandas as pd
import matplotlib.pyplot as plt

# Feature importance results
data = {
    "Feature": [
        "oldbalanceOrg",
        "newbalanceOrig",
        "amount",
        "type_TRANSFER",
        "type_PAYMENT",
        "newbalanceDest",
        "step",
        "oldbalanceDest",
        "type_CASH_IN",
        "type_CASH_OUT",
        "type_DEBIT"
    ],

    "Importance": [
        0.323701,
        0.162897,
        0.154894,
        0.072954,
        0.061811,
        0.056613,
        0.053196,
        0.041750,
        0.038238,
        0.033591,
        0.000355
    ]
}

df = pd.DataFrame(data)

# Sort features
df = df.sort_values(
    by="Importance",
    ascending=True
)

# Create graph
plt.figure(figsize=(10, 7))

plt.barh(
    df["Feature"],
    df["Importance"]
)

plt.title("FINOVA AI - Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Features")

plt.tight_layout()

# Save graph
plt.savefig(
    "data/processed/feature_importance.png",
    dpi=300
)

plt.show()

print("Feature importance graph saved successfully!")
