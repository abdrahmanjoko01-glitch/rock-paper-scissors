
# Rock Paper Scissors Game Simulation
# This program simulates the game of Rock Paper Scissors between a user and the computer.
# The user selects Rock, Paper, or Scissors, and the computer randomly selects one too.
# The program tracks wins, losses, and ties across multiple rounds.
# Rules: Rock beats Scissors, Scissors beats Paper, Paper beats Rock.
 
import random
 
# -------------------------------------------------------
# The CHOICES list holds the valid moves in the game
# -------------------------------------------------------
CHOICES = ["rock", "paper", "scissors"]
 
# -------------------------------------------------------
# Function: get_computer_choice
# Returns a random choice (rock, paper, or scissors)
# for the computer's turn
# -------------------------------------------------------
def get_computer_choice():
    return random.choice(CHOICES)
 
# -------------------------------------------------------
# Function: determine_winner
# Compares the player's choice to the computer's choice
# Returns "player", "computer", or "tie"
# -------------------------------------------------------
def determine_winner(player_choice, computer_choice):
    # If both picked the same, it's a tie
    if player_choice == computer_choice:
        return "tie"
 
    # Dictionary of winning combinations: key beats value
    winning_combinations = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }
 
    # Check if the player's choice beats the computer's choice
    if winning_combinations[player_choice] == computer_choice:
        return "player"
    else:
        return "computer"
 
# -------------------------------------------------------
# Function: play_one_round
# Plays a single round with a given player choice
# Returns the result as a string: "player", "computer", or "tie"
# -------------------------------------------------------
def play_one_round(player_choice):
    computer_choice = get_computer_choice()
    result = determine_winner(player_choice, computer_choice)
 
    # Display what each player chose
    print(f"\n  You chose:      {player_choice.capitalize()}")
    print(f"  Computer chose: {computer_choice.capitalize()}")
 
    # Display the outcome of the round
    if result == "player":
        print("  Result: You win this round!")
    elif result == "computer":
        print("  Result: Computer wins this round!")
    else:
        print("  Result: It's a tie!")
 
    return result
 
# -------------------------------------------------------
# Function: play_sample_round
# Plays one demonstration round to show the user how
# the game works before the full session begins
# -------------------------------------------------------
def play_sample_round():
    print("\n--- Sample Round (Rock vs Computer) ---")
    play_one_round("rock")
    print("---------------------------------------")
 
# -------------------------------------------------------
# Function: get_player_choice
# Prompts the user to enter a valid choice.
# Keeps asking until a valid entry is provided.
# Returns the validated lowercase choice string.
# -------------------------------------------------------
def get_player_choice():
    while True:
        user_input = input("\nEnter your choice (rock, paper, scissors) or 'quit' to stop: ").strip().lower()
 
        # Allow the player to exit the current session
        if user_input == "quit":
            return "quit"
 
        # Validate the input against the allowed choices
        if user_input in CHOICES:
            return user_input
        else:
            print("  Invalid choice. Please enter rock, paper, or scissors.")
 
# -------------------------------------------------------
# Function: get_number_of_rounds
# Asks the user how many rounds to play.
# Validates that the input is a positive integer.
# Returns the integer number of rounds.
# -------------------------------------------------------
def get_number_of_rounds():
    while True:
        user_input = input("\nHow many rounds would you like to play? ").strip()
 
        # Try to convert the input to an integer
        try:
            number = int(user_input)
 
            # Make sure the number is greater than zero
            if number <= 0:
                print("  Please enter a positive number.")
            else:
                return number
 
        except ValueError:
            print("  Invalid entry. Please enter a whole number.")
 
# -------------------------------------------------------
# Function: display_results
# Prints the final statistics after all rounds are played.
# Shows wins, losses, ties, and winning percentage.
# -------------------------------------------------------
def display_results(wins, losses, ties, total):
    print("\n========== GAME OVER: Final Results ==========")
    print(f"  Total Rounds Played : {total}")
    print(f"  Your Wins           : {wins}")
    print(f"  Computer Wins       : {losses}")
    print(f"  Ties                : {ties}")
 
    # Only calculate percentage if at least one round was played
    if total > 0:
        win_pct = (wins / total) * 100
        print(f"  Your Win Percentage : {win_pct:.1f}%")
    print("================================================\n")
 
# -------------------------------------------------------
# Function: main
# Entry point of the program.
# Shows a sample round, then runs the full game session.
# -------------------------------------------------------
def main():
    print("==========================================")
    print("   Welcome to Rock Paper Scissors!")
    print("==========================================")
 
    # Show the user how the game works with a sample round
    play_sample_round()
 
    # Ask the user how many rounds to play
    total_rounds = get_number_of_rounds()
 
    # Initialize counters for tracking results
    wins = 0
    losses = 0
    ties = 0
    rounds_played = 0
 
    print(f"\n--- Starting {total_rounds}-Round Game ---")
 
    # Loop through each round until all rounds are played
    while rounds_played < total_rounds:
        rounds_played += 1
        print(f"\n[Round {rounds_played} of {total_rounds}]")
 
        # Get a valid choice from the player
        player_choice = get_player_choice()
 
        # Allow the player to quit early
        if player_choice == "quit":
            print("  You chose to quit early.")
            break
 
        # Play the round and record the result
        result = play_one_round(player_choice)
 
        if result == "player":
            wins += 1
        elif result == "computer":
            losses += 1
        else:
            ties += 1
 
    # Show the final statistics after all rounds are complete
    display_results(wins, losses, ties, rounds_played)
 
# -------------------------------------------------------
# Run the main function only if this file is executed directly
# -------------------------------------------------------
if __name__ == "__main__":
    main()
    