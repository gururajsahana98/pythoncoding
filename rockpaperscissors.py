import random
choices = ["rock", "paper", "scissors"]

user_choice =int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors. "))
computer_choice = random.choice(choices)
users_choice = choices[user_choice]

print(f"You chose: {users_choice}")
print(f"computer chose: {computer_choice}")

if users_choice == "rock" and computer_choice == "scissors":
    print("You Win!")
elif computer_choice == "rock" and users_choice == "scissors":
    print("You lose!")
elif computer_choice > users_choice:
    print("You lose!")
elif computer_choice < users_choice:
    print("You win!")
elif computer_choice == users_choice:
    print("Its a tie!")
else:
    print("Please enter a valid input")
