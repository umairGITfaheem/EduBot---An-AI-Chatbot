# app.py
# Flask Backend for AI Chatbot — MBA Major Project

import pickle
import re
import time
from flask import Flask, request, jsonify
from flask_cors import CORS
from knowledge_base import get_response, KNOWLEDGE_BASE
from metrics_logger import log_interaction

app = Flask(__name__)
CORS(app)

# ── Load the trained model once at startup ─────────────────────────────────────
with open("chatbot_model.pkl", "rb") as f:
    bundle = pickle.load(f)

model      = bundle["model"]
vectorizer = bundle["vectorizer"]
model_name = bundle["model_name"]
print(f"Model loaded: {model_name} | Accuracy: {bundle['accuracy']*100:.2f}%")

# ── Same stopwords and preprocessor as train_model.py ─────────────────────────
STOPWORDS = {
    "i","me","my","we","our","you","your","it","is","am","are","was","were",
    "be","been","have","has","had","do","does","did","will","would","could",
    "should","a","an","the","and","but","or","if","in","on","at","for","to",
    "of","what","how","when","where","who","tell","me","give","want","need",
    "know","get","please","help","just","not","no","more","also"
}

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    tokens = [t for t in text.split() if t not in STOPWORDS and len(t) > 1]
    return " ".join(tokens)


# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "Chatbot API is running"})


@app.route("/chat", methods=["POST"])
def chat():
    """
    Main chat endpoint.
    Expects JSON: { "query": "...", "profile": { "qualification": "...", "interest": "..." } }
    Returns JSON: { "intent": "...", "confidence": ..., "response": "...", "response_time_ms": ... }
    """
    data = request.get_json()

    if not data or "query" not in data:
        return jsonify({"error": "Missing query field"}), 400

    query          = data.get("query", "").strip()
    student_profile = data.get("profile", None)

    if not query:
        return jsonify({"error": "Query cannot be empty"}), 400

    if len(query) > 500:
        return jsonify({"error": "Query too long. Please keep it under 500 characters."}), 400

    # ── Start timer ────────────────────────────────────────────────────────────
    start_time = time.time()

    # ── Preprocess and vectorize ───────────────────────────────────────────────
    cleaned = preprocess(query)
    vec     = vectorizer.transform([cleaned])

    # ── Predict intent and confidence ─────────────────────────────────────────
    intent     = model.predict(vec)[0]
    confidence = float(model.predict_proba(vec).max())

    # ── Fetch response from knowledge base ────────────────────────────────────
    response = get_response(intent, query, student_profile)

    # ── End timer ─────────────────────────────────────────────────────────────
    response_time_ms = round((time.time() - start_time) * 1000, 2)

    log_interaction(query, intent, confidence * 100, response_time_ms)

    return jsonify({
        "intent":           intent,
        "confidence":       round(confidence * 100, 2),
        "response":         response,
        "response_time_ms": response_time_ms
    })


@app.route("/profile", methods=["POST"])
def save_profile():
    """
    Save student profile for personalized recommendations.
    Expects JSON: { "name": "...", "qualification": "...", "interest": "..." }
    """
    data = request.get_json()

    required_fields = ["name", "qualification", "interest"]
    for field in required_fields:
        if field not in data or not data[field].strip():
            return jsonify({"error": f"Missing field: {field}"}), 400

    return jsonify({
        "status":  "success",
        "message": f"Profile saved for {data['name']}. "
                   f"I will now personalise recommendations based on your "
                   f"{data['qualification']} background and interest in {data['interest']}."
    })


@app.route("/intents", methods=["GET"])
def get_intents():
    """
    Returns the list of supported intents.
    Useful for the frontend to display quick reply buttons.
    """
    return jsonify({
        "intents": [
            {"id": "courses",        "label": "Courses offered"},
            {"id": "fees",           "label": "Fee structure"},
            {"id": "admissions",     "label": "Admission process"},
            {"id": "placements",     "label": "Placement statistics"},
            {"id": "recommendation", "label": "Course recommendation"}
        ]
    })


@app.route("/health", methods=["GET"])
def health():
    """
    Health check endpoint — confirms model is loaded and API is alive.
    """
    return jsonify({
        "status":     "healthy",
        "model":      model_name,
        "accuracy":   f"{bundle['accuracy']*100:.2f}%",
        "intents":    bundle["intents"]
    })


# ── Run the app ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)