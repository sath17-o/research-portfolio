"""Recompute the corrupted-condition comparison from frozen fake-class scores."""
import csv
import math
from bisect import bisect_left, bisect_right
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
CONDITIONS = ("gaussian_sigma30", "jpeg_q30", "motion_k9_angle45")
GENERATORS = {"SG2": "stylegan2", "SG3": "stylegan3_t_ffhqu_256", "SD15": "sd15_iwbf_test"}
SEEDS = (7, 42, 123)
REGIMES = ("SA", "UA")


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def read_scores(bank, condition):
    rows = read_rows(ROOT / "paper" / "scores" / f"{bank}__{condition}.csv")
    if len(rows) != 2500:
        raise ValueError(f"Unexpected score count in {bank}, {condition}")
    scores = {key: [float(row[key]) for row in rows] for key in rows[0]}
    for key, values in scores.items():
        if any(not 0 <= value <= 1 for value in values):
            raise ValueError(f"Invalid probability in {bank}, {condition}, {key}")
    return scores


def roc_auc(real_scores, fake_scores):
    """Probability that a generated face scores higher, with half credit for ties."""
    real = sorted(real_scores)
    doubled_wins = sum(bisect_left(real, s) + bisect_right(real, s) for s in fake_scores)
    return doubled_wins / (2 * len(real) * len(fake_scores))


def verify(actual, expected, label):
    if not math.isclose(actual, float(expected), abs_tol=1e-10, rel_tol=0):
        raise ValueError(f"{label}: computed {actual}, archived {expected}")


def main():
    reference = {(r["regime"], r["domain"], r["condition"]): r["auc_mean"]
                 for r in read_rows(ROOT / "external_auc.csv")}
    seed_reference = {(r["regime"], int(r["seed"])): r["corrupted9_macro_auc"]
                      for r in read_rows(ROOT / "seeds.csv")}
    by_seed = {(regime, seed): [] for regime in REGIMES for seed in SEEDS}
    wins = 0
    print("Source  Corruption             Scheduled   Uniform")
    for condition in CONDITIONS:
        real = read_scores("real_ffhq_test", condition)
        for domain, bank in GENERATORS.items():
            fake = read_scores(bank, condition)
            cell = {}
            for regime in REGIMES:
                scores = []
                for seed in SEEDS:
                    model = f"{regime}_seed{seed}"
                    value = roc_auc(real[model], fake[model])
                    scores.append(value)
                    by_seed[regime, seed].append(value)
                cell[regime] = mean(scores)
                verify(cell[regime], reference[regime, domain, condition], (regime, domain, condition))
            wins += cell["UA"] > cell["SA"]
            print(f"{domain:6}  {condition:21}  {cell['SA']:.4f}    {cell['UA']:.4f}")
    for key, values in by_seed.items():
        verify(mean(values), seed_reference[key], key)
    print(f"\nUniform higher in {wins}/9 conditions.")
    for regime in REGIMES:
        macro = mean(mean(by_seed[regime, seed]) for seed in SEEDS)
        print(f"{regime} macro ROC-AUC: {macro:.4f}")


if __name__ == "__main__":
    main()
