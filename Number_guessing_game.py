# number_guessing_game.py
import random

def get_int(prompt, min_val=None, max_val=None):
    """Ask user for an integer. Keep prompting until valid."""
    while True:
        try:
            value = int(input(prompt))
            if (min_val is not None and value < min_val) or (max_val is not None and value > max_val):
                print(f"Please enter an integer between {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("That's not a valid integer. Try again.")

def play_round(min_value=1, max_value=100, max_attempts=None):
    secret = random.randint(min_value, max_value)
    attempts = 0
    print(f"\nI'm thinking of a number between {min_value} and {max_value}. Good luck!")

    while True:
        guess = get_int(f"Enter your guess ({min_value}-{max_value}): ", min_value, max_value)
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You found the number in {attempts} attempt{'s' if attempts != 1 else ''}.")
            return attempts  # success

        if max_attempts is not None and attempts >= max_attempts:
            print(f"Out of attempts! The number was {secret}.")
            return None  # failed round

def main():
    print("=== Number Guessing Game ===")
    min_val = 1
    max_val = 100

    # Optionally let user choose difficulty
    choice = input("Choose difficulty: (E)asy 1-20, (M)edium 1-100, (H)ard 1-500, (C)ustom: ").strip().lower()
    if choice == 'e':
        min_val, max_val = 1, 20
        max_attempts = None
    elif choice == 'm':
        min_val, max_val = 1, 100
        max_attempts = None
    elif choice == 'h':
        min_val, max_val = 1, 500
        max_attempts = None
    elif choice == 'c':
        min_val = get_int("Enter minimum value: ")
        max_val = get_int("Enter maximum value: ", min_val + 1)
        max_attempts = None
    else:
        min_val, max_val = 1, 100
        max_attempts = None

    # Optionally limit attempts
    limit = input("Limit attempts? (y/n): ").strip().lower()
    if limit == 'y':
        max_attempts = get_int("Enter max attempts (e.g. 10): ", 1)

    best_score = None
    while True:
        attempts = play_round(min_val, max_val, max_attempts)
        if attempts is not None:
            if best_score is None or attempts < best_score:
                best_score = attempts
                print(f"New best score: {best_score} attempt{'s' if best_score != 1 else ''}!")
        # play again?
        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing — goodbye!")
            break

if __name__ == "__main__":
    main()
