import tkinter as tk
import random

# Function to determine winner
def check_winner(player, computer):
    if player == computer:
        return "It's a Tie!"
    elif (player == "Rock" and computer == "Scissors") or \
         (player == "Paper" and computer == "Rock") or \
         (player == "Scissors" and computer == "Paper"):
        return "You Win!"
    else:
        return "Computer Wins!"

# Function when player clicks a button
def play(player_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)

    player_label.config(text="Player: " + player_choice)
    computer_label.config(text="Computer: " + computer_choice)

    result = check_winner(player_choice, computer_choice)
    result_label.config(text=result)

# Reset function
def reset_game():
    player_label.config(text="Player: ")
    computer_label.config(text="Computer: ")
    result_label.config(text="Result will appear here")

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x300")

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=5)

scissor_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
scissor_btn.grid(row=0, column=2, padx=5)

# Display choices
player_label = tk.Label(root, text="Player: ", font=("Arial", 12))
player_label.pack(pady=5)

computer_label = tk.Label(root, text="Computer: ", font=("Arial", 12))
computer_label.pack(pady=5)

# Result
result_label = tk.Label(root, text="Result will appear here", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

# Reset Button
reset_btn = tk.Button(root, text="Reset Game", command=reset_game)
reset_btn.pack(pady=10)

# Run program
root.mainloop()
