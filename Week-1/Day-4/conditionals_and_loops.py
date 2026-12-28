score = int(input("Enter score (0-100): "))
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

n = int(input("\nEnter a number to check prime: "))
is_prime = n > 1
for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break
print("Prime:" , is_prime)

num = int(input("\nEnter a positive integer for digit analysis: "))
temp = num
rev = 0
digit_sum = 0
while temp > 0:
    d = temp % 10
    digit_sum += d
    rev = rev * 10 + d
    temp //= 10
print("Digit sum:", digit_sum, "| Reversed:", rev, "| Palindrome:", num == rev)

rows = int(input("\nEnter rows for triangle pattern: "))
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

count = int(input("\nHow many numbers to analyze? "))
total = 0
even_count = 0
odd_count = 0
for i in range(count):
    val = int(input("Enter number: "))
    total += val
    if val % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Total:", total, "| Even:", even_count, "| Odd:", odd_count)
