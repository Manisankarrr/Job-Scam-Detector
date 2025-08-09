from flask import Flask, request, jsonify
from flask_cors import CORS
from bert_model import predict_scam
import os

app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "Missing job text"}), 400

    text = data["text"]
    label, confidence, keywords = predict_scam(text)

    return jsonify({
        "label": label,
        "confidence": confidence,
        "keywords": keywords
    })

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)

