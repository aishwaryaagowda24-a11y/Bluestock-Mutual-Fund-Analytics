from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "reports" / "fund_performance_metrics.csv"

def recommend(risk_appetite, top_n=3):
    if risk_appetite not in {"Low", "Moderate", "High"}:
        raise ValueError("risk_appetite must be Low, Moderate, or High")
    if not METRICS.exists():
        raise FileNotFoundError(f"Missing {METRICS}. Run Performance_Analytics.ipynb first.")
    df = pd.read_csv(METRICS)
    df = df[df["risk_category"].astype(str).str.lower() == risk_appetite.lower()]
    return df.sort_values("sharpe", ascending=False).head(top_n)

if __name__ == "__main__":
    print(recommend("Moderate").to_string(index=False))
