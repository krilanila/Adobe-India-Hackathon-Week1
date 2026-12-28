# Adobe India Hackathon - Week 1
# Day 4: Conditional and Loop Exercises


def exercise_one():
    number = int(input("Exercise 1 - Enter an integer: ").strip())
    if number % 2 == 0:
        print(f"{number} is Even")
    else:
        print(f"{number} is Odd")


def exercise_two():
    first = int(input("Exercise 2 - Enter first number: ").strip())
    second = int(input("Enter second number: ").strip())
    third = int(input("Enter third number: ").strip())

    largest = max(first, second, third)
    print("Largest number:", largest)


def exercise_three():
    print("Exercise 3 - Numbers from 1 to 10:")
    for number in range(1, 11):
        print(number, end=" ")
    print()


def exercise_four():
    limit = int(input("Exercise 4 - Enter a positive limit: ").strip())

    if limit < 1:
        print("The limit must be greater than or equal to 1.")
        return

    total = 0
    for number in range(1, limit + 1):
        total += number

    print("Sum from 1 to", limit, "is", total)


def exercise_five():
    text = input("Exercise 5 - Enter a string: ").strip()
    vowel_count = sum(
        1 for character in text.lower()
        if character in "aeiou"
    )
    print("Number of vowels:", vowel_count)


print("ADOBE INDIA HACKATHON")
print("DAY 4: CONDITIONALS AND LOOPS")
print("-" * 40)

exercise_one()
exercise_two()
exercise_three()
exercise_four()
exercise_five()

print("-" * 40)
print("All five exercises completed.")
