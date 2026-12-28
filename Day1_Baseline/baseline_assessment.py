# Adobe India Hackathon - Week 1
# Day 1: Baseline Assessment


def run_assessment():
    score = 0
    total_questions = 5

    print("ADOBE INDIA HACKATHON")
    print("DAY 1: BASELINE ASSESSMENT")
    print("-" * 40)

    print("\nQ1: Print numbers 1 to 5.")
    for number in range(1, 6):
        print(number, end=" ")

    print("\nYour answer: 1 2 3 4 5")
    print("Expected answer: 1 2 3 4 5")
    if input("Did you answer correctly? (yes/no): ").strip().lower() == "yes":
        score += 1

    print("\nQ2: Calculate the sum of 10 and 25.")
    print("Your answer:", 10 + 25)
    print("Expected answer: 35")
    if input("Did you answer correctly? (yes/no): ").strip().lower() == "yes":
        score += 1

    print("\nQ3: Find the largest of 18, 42 and 27.")
    print("Your answer:", max([18, 42, 27]))
    print("Expected answer: 42")
    if input("Did you answer correctly? (yes/no): ").strip().lower() == "yes":
        score += 1

    print("\nQ4: Determine whether 17 is even or odd.")
    print("Your answer:", "Even" if 17 % 2 == 0 else "Odd")
    print("Expected answer: Odd")
    if input("Did you answer correctly? (yes/no): ").strip().lower() == "yes":
        score += 1

    print("\nQ5: Count vowels in 'Adobe'.")
    text = "Adobe"
    vowel_count = sum(1 for character in text if character.lower() in "aeiou")
    print("Your answer:", vowel_count)
    print("Expected answer: 3")
    if input("Did you answer correctly? (yes/no): ").strip().lower() == "yes":
        score += 1

    percentage = (score / total_questions) * 100

    print("\n" + "-" * 40)
    print("BASELINE RESULTS")
    print("Score:", score, "/", total_questions)
    print("Percentage:", round(percentage, 2), "%")
    print("-" * 40)

    if percentage >= 80:
        print("Reflection: Strong programming baseline.")
    elif percentage >= 60:
        print("Reflection: Good baseline with some areas for improvement.")
    else:
        print("Reflection: Basic concepts require additional practice.")


if __name__ == "__main__":
    run_assessment()
