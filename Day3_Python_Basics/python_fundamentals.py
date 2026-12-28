# Adobe India Hackathon - Week 1
# Day 3: Python Fundamentals


print("ADOBE INDIA HACKATHON")
print("DAY 3: PYTHON FUNDAMENTALS")
print("-" * 40)

name = input("Enter your name: ").strip()
age_text = input("Enter your age: ").strip()

try:
    age = int(age_text)
except ValueError:
    print("Invalid age. Please enter an integer.")
    age = 0

height = float(input("Enter your height in metres: ").strip())
is_student = input("Are you a student? (yes/no): ").strip().lower() == "yes"

print("\nVARIABLE OUTPUT")
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student:", is_student)

print("\nDATA TYPES")
print("Name type:", type(name).__name__)
print("Age type:", type(age).__name__)
print("Height type:", type(height).__name__)
print("Is student type:", type(is_student).__name__)

print("\nARITHMETIC EXAMPLE")
first_number = float(input("Enter the first number: ").strip())
second_number = float(input("Enter the second number: ").strip())

print("Addition:", first_number + second_number)
print("Subtraction:", first_number - second_number)
print("Multiplication:", first_number * second_number)

if second_number == 0:
    print("Division: Cannot divide by zero")
else:
    print("Division:", first_number / second_number)
