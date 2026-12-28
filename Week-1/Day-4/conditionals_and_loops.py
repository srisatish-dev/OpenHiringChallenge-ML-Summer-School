score = 86
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print("1. Grade for 86:", grade)

n = 17
is_prime = True
for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break
print("2. Is 17 prime?:", is_prime)

num = 12321
temp = num
rev = 0
digit_sum = 0
while temp > 0:
    d = temp % 10
    digit_sum += d
    rev = rev * 10 + d
    temp //= 10
print("3. 12321 -> sum:", digit_sum, "reversed:", rev, "palindrome:", num == rev)

print("4. Triangle pattern:")
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

values = [12, 7, 19, 4, 8]
even_count = 0
odd_count = 0
total = 0
for v in values:
    total += v
    if v % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("5. Total:", total, "Even:", even_count, "Odd:", odd_count)
