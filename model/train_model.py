# model/train_model.py

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Create sample dataset (temporary training data)
data = {
    "amount": [100, 2000, 50000, 70000, 150, 80000, 1200, 400],
    "device_changed": [0, 0, 1, 1, 0, 1, 0, 0],
    "velocity": [1, 2, 5, 6, 1, 7, 2, 1],
    "is_fraud": [0, 0, 1, 1, 0, 1, 0, 0]
}

df = pd.DataFrame(data)

X = df[["amount", "device_changed", "velocity"]]
y = df["is_fraud"]

model = RandomForestClassifier()

model.fit(X, y)

# Save model
with open("fraud_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved as fraud_model.pkl")