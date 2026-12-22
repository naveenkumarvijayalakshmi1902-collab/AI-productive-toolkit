from ai_client import generate_response

TESTS = [
    {
        "name": "zero_shot_sentiment",
        "prompt": "Classify as Positive, Negative, or Neutral: I love this service. Return one label.",
        "expected": "Positive",
    },
    {
        "name": "constrained_summary",
        "prompt": "Summarize in exactly 2 bullet points: AI can help people draft, summarize and organize information.",
        "expected": "Two concise bullet points",
    },
]

def run_tests():
    rows = []
    for test in TESTS:
        actual = generate_response(test["prompt"])
        rows.append({
            "test_name": test["name"],
            "prompt": test["prompt"],
            "expected": test["expected"],
            "actual": actual,
            "manual_score_1_to_5": "",
            "notes": "Review manually for correctness and format compliance",
        })
    return rows

if __name__ == "__main__":
    import pandas as pd
    pd.DataFrame(run_tests()).to_csv("evaluation_results.csv", index=False)
    print("Saved evaluation_results.csv. Fill manual scores after reviewing outputs.")
