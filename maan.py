import random

choices = ["rock", "paper", "scissor"]

print("Welcome to Rock–Paper–Scissors!")

while True:
    user = input("Enter rock, paper, or scissor (or 'quit' to stop): ").lower()
    
    if user == "quit":
        print("Thanks for playing!")
        break
    
    if user not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)

    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a draw!")
    elif (user == "rock" and computer == "scissor") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissor" and computer == "paper"):
        print("🎉 You win!")
    else:
        print("😢 You lose!")

    print()
