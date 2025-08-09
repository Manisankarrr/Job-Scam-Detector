import joblib

# Load model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Predict if a job is scam or not
def predict_scam(text):
    X = vectorizer.transform([text])
    proba = model.predict_proba(X)[0]
    label = "scam" if proba[1] > 0.5 else "not_scam"
    confidence = round(proba[1]*100 if label == "scam" else proba[0]*100, 2)
    print(f"[DEBUG] Scam: {proba[1]*100:.2f}%, Not Scam: {proba[0]*100:.2f}%")

    # (Optional) keyword hints — static for now
    keywords = []
    # scam_keywords = ["registration fee", "urgent hiring", "telegram", "processing fee", "click here"]
    # for word in scam_keywords:
    #     if word.lower() in text.lower():
    #         keywords.append(word)

    return label, confidence, keywords
