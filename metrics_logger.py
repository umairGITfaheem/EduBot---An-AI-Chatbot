# metrics_logger.py
# Logs every chatbot interaction for evaluation analysis

import csv
import os
from datetime import datetime

LOG_FILE = "interaction_logs.csv"

HEADERS = [
    "timestamp",
    "query",
    "predicted_intent",
    "confidence_percent",
    "response_time_ms",
    "query_length"
]

def log_interaction(query, intent, confidence, response_time_ms):
    """Append one interaction record to the CSV log."""
    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "timestamp":          datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "query":              query,
            "predicted_intent":   intent,
            "confidence_percent": round(confidence, 2),
            "response_time_ms":   round(response_time_ms, 2),
            "query_length":       len(query.split())
        })