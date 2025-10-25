import tkinter as tk
import random

# --- Game logic ---
def start_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    message_label.config(text="I'm thinking of a number between 1 and 100 🤔")
    guess_entry.delete(0, tk.END)

def check_guess():
    global attempts
    try:
        guess = int(guess_entry.get())
        attempts += 1
        if guess < secret_number:
            message_label.config(text="Too low! Try again 🔽")
        elif guess > secret_number:
            message_label.config(text="Too high! Try again 🔼")
        else:
            message_label.config(text=f"🎉 Correct! You guessed it in {attempts} tries.")
    except ValueError:
        message_label.config(text="Please enter a valid number!")

# --- UI (Tkinter) setup ---
root = tk.Tk()
root.title("Number Guessing Game 🎮")
root.geometry("400x300")
root.config(bg="#e6f2ff")  # light blue background

# Title label
title_label = tk.Label(root, text="Number Guessing Game", font=("Arial", 18, "bold"), bg="#e6f2ff")
title_label.pack(pady=10)

# Message label
message_label = tk.Label(root, text="Click 'Start Game' to begin!", font=("Arial", 12), bg="#e6f2ff")
message_label.pack(pady=5)

# Entry for user's guess
guess_entry = tk.Entry(root, font=("Arial", 14), width=10, justify="center")
guess_entry.pack(pady=10)

# Buttons
check_button = tk.Button(root, text="Check", font=("Arial", 12), command=check_guess, bg="#99ccff")
check_button.pack(pady=5)

start_button = tk.Button(root, text="Start Game", font=("Arial", 12), command=start_game, bg="#99ff99")
start_button.pack(pady=5)

# Run the main window loop
root.mainloop()
