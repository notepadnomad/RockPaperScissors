import random

computer_choice = ["rock", "paper", "scissors"]
computer_pick = random.choice(computer_choice)

human_pick = (input("rock, paper or scissors? ")).lower()


print(f"You have chosen: {human_pick}")
print(f"The computer has chosen: {computer_pick}")

if computer_pick == human_pick:
    print("You and the computer have tied.")
elif human_pick == "rock":
    if computer_pick == "scissors":
        print("You win.")
    else:
        print("You lose.")
elif human_pick == "paper":
    if computer_pick == "rock":
        print("You win.")
    else:
        print("You lose.")
elif human_pick == "scissors":
    if computer_pick == "paper":
        print("You win.")
    else:
        print("You lose.")
else:
    print("You did not make a correct selection")