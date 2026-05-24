"""
Nathan Ball
IS 303 - A04

Dice Game

This program lets the player roll dice against the computer across multiple rounds.
It tracks wins, losses, and ties, then displays a final scoreboard.

Inputs:
- Number of sides on the dice (int, default 6)
- Number of rounds to play (int)

Processes:
- get_positive_int(prompt): keeps asking until the user enters a valid positive integer (try/except)
- roll_dice(sides): rolls one die with the given number of sides, returns the result
- determine_winner(player_roll, computer_roll): compares rolls and returns "player", "computer", or "tie"
- play_round(sides, round_num): runs a single round, prints result, returns the outcome string
- show_scoreboard(wins, losses, ties, rounds): prints the final formatted scoreboard

Outputs:
- Result of each round (player roll vs computer roll, winner)
- Final scoreboard with wins, losses, ties, and win percentage
"""

import random

# --- Functions ---

def get_positive_int(prompt):
    """Keep asking until the user enters a valid positive integer."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Has to be a positive number. The dice gods demand it.")
            else:
                return value
        except ValueError:
            print("That's not a whole number. Decimals don't work on dice. Yet.")


def roll_dice(sides):
    """Roll one die with the given number of sides. Returns the roll as an int."""
    return random.randint(1, sides)


def determine_winner(player_roll, computer_roll):
    """Compare two rolls and return 'player', 'computer', or 'tie'."""
    if player_roll > computer_roll:
        return "player"
    elif computer_roll > player_roll:
        return "computer"
    else:
        return "tie"


def play_round(sides, round_num):
    """Run one round of the dice game. Returns the outcome string."""
    input(f"  [Round {round_num}] Press Enter to roll... ")
    player_roll = roll_dice(sides)
    computer_roll = roll_dice(sides)

    print(f"  You rolled: {player_roll}  |  Computer rolled: {computer_roll}")

    outcome = determine_winner(player_roll, computer_roll)

    if outcome == "player":
        print("  🎉 You win this round!")
    elif outcome == "computer":
        print("  💻 Computer wins this round. It studied probability. You didn't.")
    else:
        print("  🤝 It's a tie! The universe is balanced.")

    return outcome


def show_scoreboard(wins, losses, ties, rounds):
    """Print the final scoreboard with stats."""
    win_pct = (wins / rounds) * 100 if rounds > 0 else 0

    print("\n" + "=" * 40)
    print("         FINAL SCOREBOARD")
    print("=" * 40)
    print(f"  Rounds played : {rounds}")
    print(f"  Your wins     : {wins}")
    print(f"  Computer wins : {losses}")
    print(f"  Ties          : {ties}")
    print(f"  Win rate      : {win_pct:.1f}%")
    print("-" * 40)

    if wins > losses:
        print("  You beat the computer! Don't let it go to your head.")
    elif losses > wins:
        print("  The computer wins overall. It's just ones and zeros — don't take it personally.")
    else:
        print("  Perfectly balanced. As all things should be.")

    print("=" * 40 + "\n")


# --- Main Flow ---

print("=== Dice Game ===")
print("Roll against the computer. Highest roll wins each round.\n")

sides = get_positive_int("How many sides should the dice have? (default is 6): ")
rounds = get_positive_int("How many rounds do you want to play? ")

wins = 0
losses = 0
ties = 0

print()
for round_num in range(1, rounds + 1):
    outcome = play_round(sides, round_num)
    if outcome == "player":
        wins += 1
    elif outcome == "computer":
        losses += 1
    else:
        ties += 1
    print()

show_scoreboard(wins, losses, ties, rounds)
