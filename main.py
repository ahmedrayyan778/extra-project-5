import random

def dice_game():
    print("🎲 Welcome to the Dice Rolling Game!")
    print("First to reach 20 points wins.\n")

    player_score = 0
    computer_score = 0

    while player_score < 20 and computer_score < 20:
        input("Press ENTER to roll your dice...")
        player_roll = random.randint(1, 6)
        computer_roll = random.randint(1, 6)

        print(f"👉 You rolled: {player_roll}")
        print(f"💻 Computer rolled: {computer_roll}")

        if player_roll > computer_roll:
            player_score += player_roll
            print(f"You win this round! Your score: {player_score}, Computer: {computer_score}")
        elif computer_roll > player_roll:
            computer_score += computer_roll
            print(f"Computer wins this round! Your score: {player_score}, Computer: {computer_score}")
        else:
            print("It's a tie! No points.\n")

        print("-" * 40)

    if player_score >= 20:
        print("🎉 You win the game!")
    else:
        print("💻 Computer wins the game!")

if __name__ == "__main__":
    dice_game()
