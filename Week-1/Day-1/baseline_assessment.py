"""Day 1: Baseline Assessment in Python, Logic, and Data Literacy."""

from statistics import mean, median


def logic_sequence_next(seq: list[int]) -> int:
    """Predict the next term in an arithmetic or second-order difference sequence."""
    diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
    if len(set(diffs)) == 1:
        return seq[-1] + diffs[0]
    second_diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
    if len(set(second_diffs)) == 1:
        return seq[-1] + diffs[-1] + second_diffs[0]
    raise ValueError("Sequence pattern not supported")


def summarize_dataset(records: list[dict]) -> dict:
    """Compute basic data literacy metrics on a small list of student score records."""
    valid_scores = [r["score"] for r in records if isinstance(r.get("score"), (int, float))]
    missing_count = sum(1 for r in records if r.get("score") is None)
    return {
        "total_records": len(records),
        "valid_scores": len(valid_scores),
        "missing_scores": missing_count,
        "mean_score": round(mean(valid_scores), 2) if valid_scores else 0.0,
        "median_score": median(valid_scores) if valid_scores else 0.0,
    }


def run_baseline_checks() -> None:
    """Execute baseline self-checks for Python, logic, and data literacy."""
    # 1. Python expression & slicing check
    sample_text = "MLSummerSchool"
    assert sample_text[:2] == "ML"
    assert len(sample_text) == 14

    # 2. Logical sequence check
    assert logic_sequence_next([2, 5, 8, 11]) == 14
    assert logic_sequence_next([1, 4, 9, 16]) == 25

    # 3. Data literacy check
    dataset = [
        {"id": 1, "score": 78},
        {"id": 2, "score": 85},
        {"id": 3, "score": None},
        {"id": 4, "score": 92},
        {"id": 5, "score": 80},
    ]
    summary = summarize_dataset(dataset)
    assert summary["total_records"] == 5
    assert summary["missing_scores"] == 1
    assert summary["mean_score"] == 83.75
    assert summary["median_score"] == 82.5

    print("Day 1 Baseline Assessment")
    print("-" * 40)
    print(f"String check ('MLSummerSchool'[:2]): {sample_text[:2]}")
    print(f"Logic next term [1, 4, 9, 16, ?]: {logic_sequence_next([1, 4, 9, 16])}")
    print(f"Dataset summary: {summary}")
    print("All Day 1 baseline checks passed.")


if __name__ == "__main__":
    run_baseline_checks()
