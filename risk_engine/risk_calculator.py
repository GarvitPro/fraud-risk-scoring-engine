# risk_engine/risk_calculator.py

def calculate_risk_score(transaction):
    """
    Calculates risk score based on transaction behaviour.

    Input Example:
    {
        "amount": 60000,
        "device_changed": True,
        "velocity": 4
    }

    Returns:
        float risk score between 0 and 1
    """

    amount = transaction.get("amount", 0)
    device_changed = transaction.get("device_changed", False)
    velocity = transaction.get("velocity", 0)

    risk_score = 0

    # Rule 1: High amount
    if amount > 50000:
        risk_score += 0.4

    # Rule 2: Device changed
    if device_changed:
        risk_score += 0.3

    # Rule 3: High transaction frequency
    if velocity > 3:
        risk_score += 0.3

    return min(risk_score, 1.0)


# Test block (only runs if file executed directly)
if __name__ == "__main__":

    sample_transaction = {
        "amount": 70000,
        "device_changed": True,
        "velocity": 5
    }

    score = calculate_risk_score(sample_transaction)

    print("Risk Score:", score)