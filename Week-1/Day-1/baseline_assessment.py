from statistics import mean, median

def next_in_sequence(nums):
    diffs = [nums[i + 1] - nums[i] for i in range(len(nums) - 1)]
    if len(set(diffs)) == 1:
        return nums[-1] + diffs[0]
    second_diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
    return nums[-1] + diffs[-1] + second_diffs[0]

def summarize_scores(records):
    valid = [r["score"] for r in records if r["score"] is not None]
    missing = sum(1 for r in records if r["score"] is None)
    return {
        "total": len(records),
        "valid": len(valid),
        "missing": missing,
        "mean": round(mean(valid), 2),
        "median": median(valid),
    }

text = "MLSummerSchool"
dataset = [
    {"id": 1, "score": 78},
    {"id": 2, "score": 85},
    {"id": 3, "score": None},
    {"id": 4, "score": 92},
    {"id": 5, "score": 80},
]

next_val = next_in_sequence([1, 4, 9, 16])
summary = summarize_scores(dataset)

assert text[:2] == "ML"
assert next_val == 25
assert summary["missing"] == 1

print("Day 1 Baseline Assessment")
print("String slice:", text[:2])
print("Next term [1, 4, 9, 16, ?]:", next_val)
print("Dataset summary:", summary)
