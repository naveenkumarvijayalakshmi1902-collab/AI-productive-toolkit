import pandas as pd

def create_report(csv_path="evaluation_results.csv"):
    df = pd.read_csv(csv_path)
    print(df.to_string(index=False))
    if "manual_score_1_to_5" in df.columns:
        scores = pd.to_numeric(df["manual_score_1_to_5"], errors="coerce").dropna()
        if not scores.empty:
            print(f"Average manual score: {scores.mean():.2f}/5")

if __name__ == "__main__":
    create_report()
