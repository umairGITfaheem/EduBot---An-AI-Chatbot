# survey_analysis.py
# Analyses Google Forms survey export — updated for actual column names

import pandas as pd

SURVEY_FILE = "survey_responses.csv"

df = pd.read_csv(SURVEY_FILE)

# Strip whitespace from all column names
df.columns = df.columns.str.strip()

RATING_COLS = {
    "The chatbot understood my questions correctly."        : "Q3 - Understood questions",
    "The responses provided were accurate and relevant."   : "Q4 - Accurate responses",
    "The chatbot responded quickly without delays."        : "Q5 - Response speed",
    "The chatbot was easy to use and navigate."            : "Q6 - Easy to use",
    "The personalized course recommendation was helpful."  : "Q7 - Recommendation helpful",
    "I would use this chatbot again for queries."          : "Q8 - Would use again",
    "I would recommend this chatbot to other students."    : "Q9 - Would recommend",
    "Overall I am satisfied with the chatbot experience."  : "Q10 - Overall satisfaction"
}

print("=" * 55)
print("  SURVEY ANALYSIS REPORT")
print("=" * 55)
print(f"\nTotal responses : {len(df)}")

programs = df["Your program of study"].value_counts()
print(f"\nRespondents by program:")
for prog, count in programs.items():
    print(f"  {prog:<15} {count} student(s)")

years = df["Your year of study"].value_counts()
print(f"\nRespondents by year:")
for year, count in years.items():
    print(f"  {year:<10} {count} student(s)")

print(f"\nSatisfaction Ratings (out of 5)")
print(f"  {'Question':<48} {'Avg':>5}  {'Bar'}")
print(f"  {'-'*65}")

total_scores = []
for col, label in RATING_COLS.items():
    scores = pd.to_numeric(df[col], errors="coerce").dropna()
    avg    = scores.mean()
    total_scores.append(avg)
    bar    = "█" * int(avg * 4)
    print(f"  {label:<48} {avg:.2f}  {bar}")

overall_avg = sum(total_scores) / len(total_scores)
print(f"\n  {'Overall satisfaction score':<48} {overall_avg:.2f} / 5.00")
print(f"  {'Percentage satisfaction':<48} {overall_avg/5*100:.1f}%")

print(f"\nOpen Feedback")
for col in ["What did you like most about the chatbot?",
            "What could be improved?",
            "Any other comments or suggestions?"]:
    responses = df[col].dropna().replace("", pd.NA).dropna()
    print(f"\n  {col}")
    if len(responses) == 0:
        print("    No responses.")
    else:
        for r in responses:
            print(f"    - {r}")

print("\n" + "=" * 55)