"""Read saved Validation metrics and verify Development OOF capture, without fitting.

Only three fixed result CSVs are read. No corpus, essay text, or model is loaded.
"""

import csv
import math
from pathlib import Path
from time import perf_counter


ROOT = Path(__file__).resolve().parents[1]


def read_result(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    started = perf_counter()
    metrics = read_result("docs/data/phase7_tables/regression_metrics.csv")
    rf = {row["target"]: row for row in metrics if row["model"] == "Random Forest"}
    assert set(rf) == {"Vocabulary", "Grammar"}
    assert all(int(row["n_samples"]) == 762 for row in rf.values())

    oof = read_result("reports/week10/b2_oof.csv")
    heldout = [
        row for row in read_result("reports/week9/t3_heldout_predictions.csv")
        if row["split_type"] == "prompt_disjoint"
    ]
    saved = {row["essay_id"]: row for row in heldout}
    assert len(oof) == len(heldout) == len(saved) == 3812
    assert {row["essay_id"] for row in oof} == set(saved)
    assert {int(row["fold"]) for row in oof} == set(range(1, 6))

    for row in oof:
        row["large"] = max(
            abs(float(row["RF_V"]) - float(row["Vocabulary"])),
            abs(float(row["RF_G"]) - float(row["Grammar"])),
        ) >= 1.0
        row["D"] = max(
            abs(float(row["RF_V"]) - float(row["Ridge_V"])),
            abs(float(row["RF_G"]) - float(row["Ridge_G"])),
        )
        reference = saved[row["essay_id"]]
        assert int(row["fold"]) == int(reference["fold"])
        assert row["large"] == (reference["A1_RF"].lower() in ("true", "1"))

    folds = []
    for fold in range(1, 6):
        rows = [row for row in oof if int(row["fold"]) == fold]
        n = len(rows)
        k = math.ceil(0.2 * n)
        # Same tie break as calculate_c_cluster_bootstrap.py: essay_id ascending.
        ranked = sorted(rows, key=lambda row: (-row["D"], row["essay_id"]))
        selected = {row["essay_id"] for row in ranked[:k]}
        for row in rows:
            assert (row["essay_id"] in selected) == (
                saved[row["essay_id"]]["selected_D"].lower() in ("true", "1")
            )
        large = sum(row["large"] for row in rows)
        caught = sum(row["large"] for row in ranked[:k])
        folds.append((fold, n, large, k, caught, k * large / n))

    total_n, total_large, total_k, total_caught = (
        sum(row[index] for row in folds) for index in range(1, 5)
    )
    expected = math.fsum(row[5] for row in folds)
    print("Validation RF (N=762; saved regression_metrics.csv):")
    print(f"MAE_V={float(rf['Vocabulary']['mae']):.12f}")
    print(f"MAE_G={float(rf['Grammar']['mae']):.12f}")
    print("Development OOF: D = max(|RF_V-Ridge_V|, |RF_G-Ridge_G|)")
    print("Large error: max(|RF_V-y_V|, |RF_G-y_G|) >= 1.0")
    print("Budget per fold: ceil(0.20*N_f); random expectation: sum(k_f*K_f/N_f)")
    print(f"N={total_n}, large_errors={total_large}, selected={total_k}")
    print(f"D_caught={total_caught}/{total_large}, expected_random={expected:.6f}, delta={total_caught-expected:+.6f}")
    print("fold    N    K    k  D_caught  expected_random")
    for fold, n, large, k, caught, exp in folds:
        print(f"{fold:4d} {n:4d} {large:4d} {k:4d} {caught:9d} {exp:16.6f}")
    print("CHECK: recomputed labels and D queues match saved A1_RF/selected_D.")
    print(f"Elapsed_seconds={perf_counter()-started:.6f}")


if __name__ == "__main__":
    main()
