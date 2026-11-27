"""Recompute the nine-condition macro ROC-AUC comparison from frozen summaries."""
import csv
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def main():
    with (ROOT / "external_auc.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))
    conditions = {
        (row["domain"], row["condition"]): {}
        for row in rows if row["condition"] != "clean"
    }
    for row in rows:
        if row["condition"] != "clean":
            conditions[row["domain"], row["condition"]][row["regime"]] = float(row["auc_mean"])
    assert len(conditions) == 9
    wins = sum(values["UA"] > values["SA"] for values in conditions.values())
    print(f"Uniform augmentation exceeds scheduled augmentation in {wins}/{len(conditions)} conditions.")
    with (ROOT / "seeds.csv").open(newline="") as source:
        seeds = list(csv.DictReader(source))
    for regime in ("BASE", "SA", "UA"):
        scores = [float(row["corrupted9_macro_auc"]) for row in seeds if row["regime"] == regime]
        assert len(scores) == 3
        macro = mean(scores)
        assert abs(macro - mean(values[regime] for values in conditions.values())) < 1e-6
        print(f"{regime}: macro ROC-AUC {macro:.4f}")


if __name__ == "__main__":
    main()
