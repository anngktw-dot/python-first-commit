import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def analyze(filename):
    df = pd.read_csv(filename)
    prices = df["price_per_unit"].to_numpy()
    mean = np.mean(prices)
    median = np.median(df["quantity"].to_numpy())
    std = np.std(prices)
    df["total_price"] = df["quantity"] * df["price_per_unit"]
    revenue = df.groupby("supplier")["total_price"].sum()
    categories = df.groupby("category")["quantity"].sum()
    df.loc[df["quantity"] < 100].to_csv("low_supply.csv", index=False)
    print(df.sort_values("total_price", ascending=False).head(3).to_string(index=False))
    report = (
        f"Звіт про постачання\n"
        f"Середня ціна: {mean:.2f}\n"
        f"Медіана кількості: {median:.2f}\n"
        f"Стандартне відхилення ціни (ddof=0): {std:.2f}\n"
        f"Постачальник з найбільшою загальною вартістю: {revenue.idxmax()} ({revenue.max():.2f})\n"
        "Дефіцитні поставки: low_supply.csv\n"
        "Кількість за категоріями:\n"
        + "\n".join(f"{key}: {value}" for key, value in categories.items()) + "\n"
    )
    Path("report.txt").write_text(report, encoding="utf-8")
    print(report)
    fig, ax = plt.subplots()
    categories.plot(kind="bar", ax=ax)
    ax.set_title("Quantity by category")
    ax.set_ylabel("Quantity")
    ax.set_xlabel("Category")
    ax.tick_params(axis="x", rotation=0)
    fig.tight_layout()
    fig.savefig("categories.png", dpi=150)
    plt.close(fig)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="?", default="supplies.csv")
    analyze(parser.parse_args().csv)
