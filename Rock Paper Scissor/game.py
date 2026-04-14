
import random

print("=== Rock Paper Scissors Game ===")

# options
choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0

while True:
    print("\nChoose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_input = input("Enter your choice (1-3): ")

    if user_input not in ["1", "2", "3"]:
        print("Invalid input! Please enter 1, 2 or 3.")
        continue

    user = choices[int(user_input) - 1]
    computer = random.choice(choices)

    print("You chose:", user)
    print("Computer chose:", computer)

    # result logic
    if user == computer:
        print("It's a tie!")

    elif (user == "Rock" and computer == "Scissors") or \
         (user == "Scissors" and computer == "Paper") or \
         (user == "Paper" and computer == "Rock"):
        print("You win!")
        user_score += 1

    else:
        print("Computer wins!")
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score}")

    again = input("Play again? (y/n): ").lower()
    if again != "y":
        print("\nFinal Score:")
        print(f"You: {user_score} | Computer: {computer_score}")
        print("Thanks for playing!")
        break