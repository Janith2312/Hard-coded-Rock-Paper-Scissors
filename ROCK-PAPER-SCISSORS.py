import random

score = {"user": 0, "computer": 0}

# 1. Start an infinite loop to keep the rounds going
while True:
    # 2. These MUST be inside the loop so they change every single round
    computer = random.choice(["rock", "paper", "scissors"])
    user = input("\nEnter your choice (rock, paper, scissors): ").lower()

    # 3. Game round logic
    if computer == user:
        print(f"It's a tie! Both chose {user}.")
        score["user"] += 1
        score["computer"] += 1
    else:
        if computer == "rock" and user == "scissors":
            print("Computer wins! Rock beats scissors.")
            score["computer"] += 1  # Added this so computer gets a point here
        elif computer == "paper" and user == "rock":
            print("Computer wins! Paper beats rock.")
            score["computer"] += 1
        elif computer == "scissors" and user == "paper":
            print("Computer wins! Scissors beats paper.")
            score["computer"] += 1
        else:
            print(f"You win! {user} beats {computer}.")
            score["user"] += 1

    # 4. Display current score after the round
    print(f"Current Score -> User: {score['user']} | Computer: {score['computer']}\n")

    # 5. Check if someone reached 3 points to end the game
    if score["user"] >= 3 or score["computer"] >= 3:
        print("=" * 30)
        print("GAME OVER!")
        print("Final Scores:")
        for player, points in score.items():
            print(f"{player.capitalize()}: {points}")
        print("=" * 30)
        
        break  # 6. This stops the loop and exits the game
