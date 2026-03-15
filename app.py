from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/transaction", methods=["POST"])
def transaction():

    data = request.json

    amount = data.get("amount")
    location = data.get("location")
    device = data.get("device")

    risk_score = 0.1

    if amount > 50000:
        risk_score += 0.3

    flagged = risk_score > 0.5

    return jsonify({
        "risk_score": risk_score,
        "flagged": flagged
    })


if __name__ == "__main__":
    app.run(debug=True)