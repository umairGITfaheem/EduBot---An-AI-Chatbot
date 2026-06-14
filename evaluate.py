# evaluate.py
# Generates evaluation summary from interaction_logs.csv

import pandas as pd
import json

LOG_FILE = "interaction_logs.csv"

df = pd.read_csv(LOG_FILE)

print("=" * 55)
print("  CHATBOT EVALUATION REPORT")
print("=" * 55)

# ── Basic stats ────────────────────────────────────────────
total = len(df)
print(f"\nTotal interactions logged   : {total}")
print(f"Unique queries              : {df['query'].nunique()}")

# ── Response time ──────────────────────────────────────────
print(f"\nResponse Time (ms)")
print(f"  Average  : {df['response_time_ms'].mean():.2f} ms")
print(f"  Minimum  : {df['response_time_ms'].min():.2f} ms")
print(f"  Maximum  : {df['response_time_ms'].max():.2f} ms")
print(f"  Std Dev  : {df['response_time_ms'].std():.2f} ms")

# ── Confidence scores ──────────────────────────────────────
print(f"\nConfidence Score (%)")
print(f"  Average  : {df['confidence_percent'].mean():.2f}%")
print(f"  Minimum  : {df['confidence_percent'].min():.2f}%")
print(f"  Maximum  : {df['confidence_percent'].max():.2f}%")

# ── Intent distribution ────────────────────────────────────
print(f"\nIntent Distribution")
intent_counts = df['predicted_intent'].value_counts()
for intent, count in intent_counts.items():
    pct = count / total * 100
    print(f"  {intent:<20} {count:>4} queries  ({pct:.1f}%)")

# ── Confidence by intent ───────────────────────────────────
print(f"\nAverage Confidence by Intent")
conf_by_intent = df.groupby('predicted_intent')['confidence_percent'].mean()
for intent, conf in conf_by_intent.items():
    print(f"  {intent:<20} {conf:.2f}%")

# ── Low confidence queries (potential failures) ────────────
low_conf = df[df['confidence_percent'] < 50]
print(f"\nLow Confidence Queries (< 50%): {len(low_conf)}")
if len(low_conf) > 0:
    for _, row in low_conf.iterrows():
        print(f"  [{row['predicted_intent']}] {row['query'][:60]}")

# ── Save summary to JSON for report ───────────────────────
summary = {
    "total_interactions":      total,
    "avg_response_time_ms":    round(df['response_time_ms'].mean(), 2),
    "avg_confidence_pct":      round(df['confidence_percent'].mean(), 2),
    "intent_distribution":     intent_counts.to_dict(),
    "low_confidence_count":    len(low_conf)
}
with open("evaluation_summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print(f"\nSummary saved → evaluation_summary.json")
print("=" * 55)