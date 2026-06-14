# test_model.py — verify the saved model with sample queries

import pickle
import re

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

with open("chatbot_model.pkl", "rb") as f:
    bundle = pickle.load(f)

model      = bundle["model"]
vectorizer = bundle["vectorizer"]

test_queries = [
    "What courses do you offer in computer science?",
    "How much is the tuition fee per semester?",
    "What documents do I need for admission?",
    "What is the placement rate for MBA graduates?",
    "I have a background in commerce, what course should I choose?",
    "Tell me about scholarships available",
    "When does the next batch start?",
    "I want to know about engineering programs",
]

print(f"Model: {bundle['model_name']} | Accuracy: {bundle['accuracy']*100:.2f}%\n")
print(f"{'Query':<55} {'Predicted Intent'}")
print("-" * 75)
for q in test_queries:
    cleaned = preprocess(q)
    vec     = vectorizer.transform([cleaned])
    intent  = model.predict(vec)[0]
    proba   = model.predict_proba(vec).max()
    print(f"{q:<55} {intent}  ({proba*100:.0f}% confidence)")