# train_model.py
# ML Intent Classifier for AI Chatbot — MBA Major Project
# Trains Naive Bayes and Logistic Regression, saves the best model

import pandas as pd
import numpy as np
import pickle
import json
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix
)
import re

# ── 1. Load the dataset ────────────────────────────────────────────────────────
df = pd.read_csv("./dataset/training_data.csv")
print(f"Dataset loaded: {len(df)} rows")
print(f"Intent distribution:\n{df['intent'].value_counts()}\n")

# ── 2. NLP preprocessing ───────────────────────────────────────────────────────
# Simple stopwords list — no NLTK dependency needed
STOPWORDS = {
    "i", "me", "my", "we", "our", "you", "your", "it", "is", "am", "are",
    "was", "were", "be", "been", "being", "have", "has", "had", "do", "does",
    "did", "will", "would", "could", "should", "may", "might", "shall",
    "can", "a", "an", "the", "and", "but", "or", "so", "if", "in", "on",
    "at", "by", "for", "to", "of", "up", "out", "as", "into", "about",
    "with", "from", "that", "this", "these", "those", "what", "how", "when",
    "where", "who", "which", "there", "any", "all", "some", "more", "also",
    "just", "not", "no", "please", "tell", "me", "give", "want", "need",
    "know", "get", "like", "much", "many", "help"
}

def preprocess(text):
    """Lowercase, remove punctuation, tokenize, remove stopwords."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)   # remove punctuation
    tokens = text.split()
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 1]
    return " ".join(tokens)

df["cleaned"] = df["query"].apply(preprocess)
print("Sample preprocessed queries:")
print(df[["query", "cleaned", "intent"]].head(6).to_string(index=False))
print()

# ── 3. Train/test split (80:20) ────────────────────────────────────────────────
X = df["cleaned"]
y = df["intent"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Training samples: {len(X_train)}")
print(f"Testing  samples: {len(X_test)}\n")

# ── 4. TF-IDF vectorization ────────────────────────────────────────────────────
vectorizer = TfidfVectorizer(
    max_features=500,     # top 500 most informative words
    ngram_range=(1, 2),   # unigrams AND bigrams (e.g. "tuition fee")
    min_df=1
)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec  = vectorizer.transform(X_test)

# ── 5. Train both models ───────────────────────────────────────────────────────
models = {
    "Naive Bayes": MultinomialNB(alpha=0.5),
    "Logistic Regression": LogisticRegression(max_iter=200, random_state=42)
}

results = {}
for name, model in models.items():
    model.fit(X_train_vec, y_train)
    preds = model.predict(X_test_vec)
    acc = accuracy_score(y_test, preds)
    results[name] = {"model": model, "accuracy": acc, "predictions": preds}
    print(f"{'='*50}")
    print(f"  {name}")
    print(f"  Accuracy: {acc*100:.2f}%")
    print(f"\n  Classification Report:")
    print(classification_report(y_test, preds, target_names=sorted(y.unique())))
    print(f"\n  Confusion Matrix:")
    print(confusion_matrix(y_test, preds, labels=sorted(y.unique())))
    print()

# ── 6. Pick the best model and save ───────────────────────────────────────────
best_name = max(results, key=lambda n: results[n]["accuracy"])
best_model = results[best_name]["model"]
best_acc   = results[best_name]["accuracy"]
print(f"Best model: {best_name} ({best_acc*100:.2f}%)")

# Save model and vectorizer together as a bundle
bundle = {
    "model": best_model,
    "vectorizer": vectorizer,
    "model_name": best_name,
    "accuracy": best_acc,
    "intents": sorted(y.unique().tolist())
}
with open("chatbot_model.pkl", "wb") as f:
    pickle.dump(bundle, f)
print("\nModel saved → chatbot_model.pkl")

# Save a human-readable summary for the report
summary = {
    "best_model": best_name,
    "accuracy": round(best_acc * 100, 2),
    "train_size": len(X_train),
    "test_size": len(X_test),
    "intents": sorted(y.unique().tolist()),
    "features": 500
}
with open("model_summary.json", "w") as f:
    json.dump(summary, f, indent=2)
print("Summary saved → model_summary.json")