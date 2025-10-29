import random

choices = ["rock", "paper", "scissors"]
score = 0
is_running = True

while is_running:
    user_input = input("Enter your choice (rock, paper, scissors or quit): ").lower()

    if user_input == "quit":
        print("Thanks for playing!")
        break
    elif user_input not in choices:
        print("Invalid choice, try again.")
        continue

    choice = random.choice(choices)

    if user_input == choice:
        print(f"Tie! The computer also chose {choice}.")
    elif (user_input == "paper" and choice == "rock") or \
         (user_input == "scissors" and choice == "paper") or \
         (user_input == "rock" and choice == "scissors"):
        score += 1
        print(f"You Win! The computer chose {choice}. Your score is {score}.")
    else:
        score -= 1
        print(f"You Lose! The computer chose {choice}. Your score is {score}.")