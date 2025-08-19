# Analysis script for E-commerce Retention (2024)
# Email (verification): 24ds3000004@ds.study.iitm.ac.in

import pandas as pd
import matplotlib.pyplot as plt

TARGET = 85.0

def load_data(path="data/retention_2024.csv"):
    return pd.read_csv(path)

def compute_metrics(df):
    avg = round(df["RetentionRate"].mean(), 2)
    shortfall = round(TARGET - avg, 2)
    rel_needed = round((TARGET - avg) / avg * 100, 2)
    df["QoQChange"] = df["RetentionRate"].diff()
    df["QoQChangePct"] = df["RetentionRate"].pct_change() * 100
    return avg, shortfall, rel_needed, df

def plot_trend(df, out_path="figures/retention_trend.png"):
    plt.figure()
    plt.plot(df["Quarter"], df["RetentionRate"], marker="o")
    plt.axhline(TARGET, linestyle="--")
    plt.title("Customer Retention Rate - 2024 Trend")
    plt.xlabel("Quarter")
    plt.ylabel("Retention Rate")
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def plot_vs_target(df, out_path="figures/retention_vs_target.png"):
    plt.figure()
    plt.bar(df["Quarter"], df["RetentionRate"])
    plt.axhline(TARGET, linestyle="--")
    plt.title("Retention Rate vs Industry Target (85)")
    plt.xlabel("Quarter")
    plt.ylabel("Retention Rate")
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def main():
    df = load_data()
    avg, shortfall, rel_needed, df = compute_metrics(df)
    print(f"Average retention (2024): {avg}")
    print(f"Shortfall vs target (85): {shortfall}")
    print(f"Relative lift needed (%): {rel_needed}")
    print("\nQuarterly QoQ Changes:")
    print(df[["Quarter", "RetentionRate", "QoQChange", "QoQChangePct"]])
    plot_trend(df)
    plot_vs_target(df)
    print("\nFigures saved under figures/.")

if __name__ == "__main__":
    main()
