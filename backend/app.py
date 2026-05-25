from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re
import os

app = Flask(__name__)
CORS(app)  # Allow React frontend to call this API

# ── Load Model & Vectorizer ───────────────────────────────────────────────────
print("Loading model...")
with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)
with open("model/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)
print("Model loaded successfully!")

# ── Text Cleaning (same as training) ─────────────────────────────────────────
def clean_text(text):
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = text.lower().strip()
    return text

# ── Routes ────────────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return jsonify({"message": "Sentiment Analysis API is running!"})

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    if not data or 'review' not in data:
        return jsonify({"error": "Please provide a review text"}), 400

    review = data['review'].strip()
    if len(review) < 5:
        return jsonify({"error": "Review is too short"}), 400

    # Clean and vectorize
    cleaned = clean_text(review)
    vectorized = vectorizer.transform([cleaned])

    # Predict
    prediction = model.predict(vectorized)[0]
    probability = model.predict_proba(vectorized)[0]

    sentiment = "Positive" if prediction == 1 else "Negative"
    confidence = round(float(max(probability)) * 100, 2)

    return jsonify({
        "sentiment": sentiment,
        "confidence": confidence,
        "review": review
    })

# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True, port=5000)
