import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", help="JMeter .jtl CSV result files")
    parser.add_argument("--out", default="results/analysis")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in args.files:
        df = pd.read_csv(name)
        if "timeStamp" not in df.columns or "elapsed" not in df.columns:
            raise SystemExit(f"{name}: expected JMeter CSV columns timeStamp and elapsed")
        elapsed = pd.to_numeric(df["elapsed"], errors="coerce").dropna()
        success = df["success"].astype(str).str.lower().eq("true") if "success" in df else pd.Series([True]*len(df))
        seconds = (pd.to_numeric(df["timeStamp"], errors="coerce").max() -
                   pd.to_numeric(df["timeStamp"], errors="coerce").min()) / 1000
        rows.append({
            "file": Path(name).name, "samples": len(elapsed),
            "throughput_rps": round(len(elapsed)/seconds, 2) if seconds and seconds > 0 else None,
            "error_pct": round((1-success.mean())*100, 2),
            "avg_ms": round(elapsed.mean(), 2),
            "p90_ms": round(elapsed.quantile(.90), 2),
            "p95_ms": round(elapsed.quantile(.95), 2),
            "p99_ms": round(elapsed.quantile(.99), 2),
        })
    report = pd.DataFrame(rows)
    report.to_csv(out/"summary.csv", index=False)
    ax = report.plot(x="file", y=["p90_ms","p95_ms","p99_ms"], marker="o")
    ax.set_ylabel("Response time (ms)")
    ax.set_title("JMeter response-time percentiles")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(out/"percentiles.png", dpi=160)
    print(report.to_string(index=False))
if __name__ == "__main__":
    main()
