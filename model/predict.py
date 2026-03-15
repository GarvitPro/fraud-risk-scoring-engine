# model/predict.py

import pickle

# Load trained model
with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_fraud(transaction):

    amount = transaction.get("amount", 0)
    device_changed = transaction.get("device_changed", 0)
    velocity = transaction.get("velocity", 0)

    features = [[amount, device_changed, velocity]]

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    return {
        "is_fraud": int(prediction),
        "fraud_probability": float(probability)
    }


if __name__ == "__main__":

    sample_transaction = {
        "amount": 75000,
        "device_changed": 1,
        "velocity": 6
    }

    result = predict_fraud(sample_transaction)

    print(result)