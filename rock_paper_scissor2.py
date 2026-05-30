import random
import tkinter as tk

# Core game logic to evaluate winner based on rules
def play_round(user_choice):
    # 1. Computer makes a random choice
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    
    # 2. Determine the outcome rules
    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
    else:
        result = "Computer Wins! 🤖"
        
    # 3. Update the labels in the Tkinter GUI window
    user_choice_label.config(text=f"Your Choice: {user_choice}")
    comp_choice_label.config(text=f"Computer's Choice: {computer_choice}")
    final_result_label.config(text=result)

# Initialize the main Tkinter window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x350")
root.config(bg="#2C3E50")

# Header Label
header = tk.Label(
    root, 
    text="Rock, Paper, Scissors", 
    font=("Arial", 20, "bold"), 
    fg="#ECF0F1", 
    bg="#2C3E50"
)
header.pack(pady=20)

# Frame container for choice selection buttons
button_frame = tk.Frame(root, bg="#2C3E50")
button_frame.pack(pady=10)

# User Action Buttons
rock_btn = tk.Button(
    button_frame, text="Rock 🪨", font=("Arial", 12, "bold"), width=10, bg="#E67E22", fg="white",
    command=lambda: play_round("Rock")
)
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(
    button_frame, text="Paper 📄", font=("Arial", 12, "bold"), width=10, bg="#3498DB", fg="white",
    command=lambda: play_round("Paper")
)
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(
    button_frame, text="Scissors ✂️", font=("Arial", 12, "bold"), width=10, bg="#2ECC71", fg="white",
    command=lambda: play_round("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=10)

# Gameplay Display Status Labels
user_choice_label = tk.Label(root, text="Your Choice: -", font=("Arial", 12), fg="#BDC3C7", bg="#2C3E50")
user_choice_label.pack(pady=5)

comp_choice_label = tk.Label(root, text="Computer's Choice: -", font=("Arial", 12), fg="#BDC3C7", bg="#2C3E50")
comp_choice_label.pack(pady=5)

# Game Outcome Banner Label
final_result_label = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="#F1C40F", bg="#2C3E50")
final_result_label.pack(pady=20)

# Run the GUI continuous event loop
root.mainloop()
