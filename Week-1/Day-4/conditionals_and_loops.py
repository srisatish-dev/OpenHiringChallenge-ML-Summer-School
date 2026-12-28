"""Day 4: Five Conditional and Loop Exercises."""

import math


def classify_grade(score: int) -> str:
    """Exercise 1: Classify a numeric score (0-100) into a letter grade."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def is_prime(n: int) -> bool:
    """Exercise 2: Determine whether an integer n is prime using a bounded loop."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for factor in range(3, limit + 1, 2):
        if n % factor == 0:
            return False
    return True


def analyze_digits(n: int) -> tuple[int, int, bool]:
    """Exercise 3: Return (digit_sum, reversed_number, is_palindrome) using a while loop."""
    if n < 0:
        raise ValueError("Only non-negative integers are supported")
    original = n
    digit_sum = 0
    reversed_num = 0
    if n == 0:
        return 0, 0, True
    while n > 0:
        digit = n % 10
        digit_sum += digit
        reversed_num = reversed_num * 10 + digit
        n //= 10
    return digit_sum, reversed_num, original == reversed_num


def right_triangle_pattern(rows: int) -> list[str]:
    """Exercise 4: Generate a numeric right-triangle pattern using nested loops."""
    lines = []
    for i in range(1, rows + 1):
        row_items = [str(j) for j in range(1, i + 1)]
        lines.append(" ".join(row_items))
    return lines


def compute_dataset_stats(values: list[int]) -> dict:
    """Exercise 5: Compute min, max, sum, even count, and odd count via iteration."""
    if not values:
        raise ValueError("Dataset cannot be empty")
    minimum = maximum = values[0]
    total = even_count = odd_count = 0
    for val in values:
        if val < minimum:
            minimum = val
        if val > maximum:
            maximum = val
        total += val
        if val % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return {
        "min": minimum,
        "max": maximum,
        "sum": total,
        "mean": round(total / len(values), 2),
        "even_count": even_count,
        "odd_count": odd_count,
    }


def run_tests() -> None:
    """Verify all five exercises with assertions."""
    assert classify_grade(95) == "A"
    assert classify_grade(72) == "C"
    assert classify_grade(50) == "F"

    assert [x for x in range(1, 20) if is_prime(x)] == [2, 3, 5, 7, 11, 13, 17, 19]

    assert analyze_digits(12321) == (9, 12321, True)
    assert analyze_digits(450) == (9, 54, False)

    assert right_triangle_pattern(3) == ["1", "1 2", "1 2 3"]

    stats = compute_dataset_stats([12, 7, 19, 4, 8])
    assert stats == {"min": 4, "max": 19, "sum": 50, "mean": 10.0, "even_count": 3, "odd_count": 2}

    print("Day 4: Five Conditional & Loop Exercises")
    print("-" * 44)
    print(f"1. Grade for 86        : {classify_grade(86)}")
    print(f"2. Primes < 20         : {[x for x in range(1, 20) if is_prime(x)]}")
    print(f"3. Digit analysis 12321: {analyze_digits(12321)}")
    print("4. Triangle (rows=4):")
    for line in right_triangle_pattern(4):
        print(f"   {line}")
    print(f"5. Dataset stats       : {stats}")
    print("All 5 exercise test suites passed.")


if __name__ == "__main__":
    run_tests()
