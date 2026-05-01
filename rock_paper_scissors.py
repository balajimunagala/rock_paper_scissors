import random

def get_choices():
    choices = ["rock", "paper", "scissors"]
    user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
    while user_choice not in choices:
        user_choice = input("Invalid choice. Please enter rock, paper, or scissors: ").lower()
    return user_choice

def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    winning_map = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
    }

    if user_choice == computer_choice:
        return "It's a tie!"
    elif winning_map[user_choice] == computer_choice:
        return "You win!"
    else:
        return "Computer wins!"
    
def play_game():
    user_choice = get_choices()
    print(f"You chose: {user_choice}")
    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")
    result = determine_winner(user_choice, computer_choice)
    print(result)

if __name__ == "__main__":    play_game()
