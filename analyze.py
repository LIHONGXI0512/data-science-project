"""Reproduce the public portfolio charts from Macao's published annual figures."""

from csv import DictReader
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
PAPER = "#f8f7f3"
GREEN = "#145c42"
ORANGE = "#ab481f"


def read_indicators(filename):
    with (ROOT / filename).open(newline="", encoding="utf-8") as source:
        return [{column: int(value) for column, value in row.items()}
                for row in DictReader(source)]


def main():
    annual = read_indicators("annual-indicators.csv")
    baseline = next(row for row in annual if row["year"] == 2019)
    years = [row["year"] for row in annual]

    plt.rcParams.update({
        "figure.facecolor": PAPER, "axes.facecolor": PAPER,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titleweight": "bold", "font.size": 11,
    })
    figure, axis = plt.subplots(figsize=(8.4, 3.3), layout="constrained")
    for column, label, color, marker, style in [
        ("visitor_arrivals", "Visitor arrivals", GREEN, "o", "-"),
        ("ggr_mop_million", "Gross gaming revenue", ORANGE, "s", "--"),
    ]:
        index = [100 * row[column] / baseline[column] for row in annual]
        axis.plot(years, index, color=color, marker=marker, linestyle=style,
                  linewidth=2, label=label)
        print(f"2024 {label.lower()}: {index[-1]:.1f}% of 2019")
    axis.axhline(100, color="#77746b", linewidth=0.8)
    axis.set(title="Macao tourism and gaming recovery", ylabel="Index (2019 = 100)",
             xticks=years, ylim=(0, 115))
    axis.grid(axis="y", alpha=0.2)
    axis.legend(frameon=False, loc="lower right")
    figure.savefig(ROOT / "recovery.png", dpi=145)
    plt.close(figure)

    industry = read_indicators("industry-value-added.csv")
    shares = [100 * row["gaming_mop_million"] / row["all_industries_mop_million"]
              for row in industry]
    figure, axis = plt.subplots(figsize=(7, 3.5), layout="constrained")
    bars = axis.bar([str(row["year"]) for row in industry], shares,
                    width=0.5, color=["#7eae98", GREEN])
    axis.bar_label(bars, labels=[f"{share:.1f}%" for share in shares], padding=5)
    axis.set(title="Gaming share of Macao’s gross value added",
             ylabel="Share of all industry GVA (%)", ylim=(0, 55))
    axis.set_axisbelow(True)
    axis.grid(axis="y", alpha=0.2)
    figure.savefig(ROOT / "gaming-share.png", dpi=145)
    plt.close(figure)
    print(f"2024 gaming share of all-industry GVA: {shares[-1]:.1f}%")


if __name__ == "__main__":
    main()
