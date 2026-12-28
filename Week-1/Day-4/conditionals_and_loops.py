import math

def classify_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def analyze_digits(n):
    original = n
    total = 0
    rev = 0
    while n > 0:
        d = n % 10
        total += d
        rev = rev * 10 + d
        n //= 10
    return total, rev, original == rev

def print_triangle(rows):
    for i in range(1, rows + 1):
        print(" ".join(str(j) for j in range(1, i + 1)))

def dataset_stats(values):
    even_count = sum(1 for v in values if v % 2 == 0)
    odd_count = len(values) - even_count
    return min(values), max(values), sum(values), even_count, odd_count

print("1. Grade for 86:", classify_grade(86))
print("2. Primes < 20:", [x for x in range(1, 20) if is_prime(x)])
print("3. Digit analysis 12321:", analyze_digits(12321))
print("4. Triangle (rows=4):")
print_triangle(4)
print("5. Stats (min, max, sum, even, odd):", dataset_stats([12, 7, 19, 4, 8]))
