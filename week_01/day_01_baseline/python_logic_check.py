name = "Satish"
age = 19
cgpa = 8.7
is_enrolled = True

print("Name:", name, "| Type:", type(name).__name__)
print("Age:", age, "| Type:", type(age).__name__)
print("CGPA:", cgpa, "| Type:", type(cgpa).__name__)
print("Enrolled:", is_enrolled, "| Type:", type(is_enrolled).__name__)

a = 24
b = 7
print("\nArithmetic:")
print("Add:", a + b)
print("Sub:", a - b)
print("Mul:", a * b)
print("Div:", round(a / b, 2))
print("Floor Div:", a // b)
print("Mod:", a % b)

num = int(input("\nEnter an integer: "))
print("Cube:", num ** 3)
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

scores = [78, 85, 92, 80, 90]
total = 0
for s in scores:
    total += s
print("\nSample scores:", scores)
print("Total:", total, "| Average:", total / len(scores))
