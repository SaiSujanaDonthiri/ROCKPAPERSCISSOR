import tkinter as tk
import random

# Initialize scores
user_score = 0
computer_score = 0

# Function to determine the winner
def play(choice):
    global user_score, computer_score
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    # Display both choices
    label_user_choice.config(text=f"🧍 You chose: {choice}")
    label_computer_choice.config(text=f"💻 Computer chose: {computer_choice}")

    # Determine winner
    if choice == computer_choice:
        result_text = "😐 It's a Tie!"
        color = "#ffeb3b"
    elif (choice == "Rock" and computer_choice == "Scissors") or \
         (choice == "Paper" and computer_choice == "Rock") or \
         (choice == "Scissors" and computer_choice == "Paper"):
        result_text = "🎉 You Win!"
        color = "#81c784"
        user_score += 1
    else:
        result_text = "😞 You Lose!"
        color = "#e57373"
        computer_score += 1

    # Update result and score labels
    label_result.config(text=result_text, bg=color)
    label_score.config(text=f"🏆 Score: You {user_score} - {computer_score} Computer")

# Function to reset the game
def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    label_user_choice.config(text="🧍 You chose: —")
    label_computer_choice.config(text="💻 Computer chose: —")
    label_result.config(text="Make your move!", bg="#bbdefb")
    label_score.config(text="🏆 Score: You 0 - 0 Computer")

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors Game 🎮")
root.geometry("420x480")
root.configure(bg="#e3f2fd")

# Title
tk.Label(root, text="🪨📄✂️ Rock Paper Scissors", font=("Comic Sans MS", 20, "bold"), bg="#1e88e5", fg="white", pady=10).pack(fill="x")

# Instructions
tk.Label(root, text="Choose your move below 👇", font=("Arial", 12), bg="#e3f2fd", fg="#0d47a1").pack(pady=10)

# Frame for buttons
frame_buttons = tk.Frame(root, bg="#e3f2fd")
frame_buttons.pack(pady=15)

# Buttons for user input
btn_style = {"width": 10, "height": 2, "font": ("Arial", 12, "bold"), "fg": "white"}

tk.Button(frame_buttons, text="🪨 Rock", bg="#42a5f5", command=lambda: play("Rock"), **btn_style).grid(row=0, column=0, padx=10)
tk.Button(frame_buttons, text="📄 Paper", bg="#66bb6a", command=lambda: play("Paper"), **btn_style).grid(row=0, column=1, padx=10)
tk.Button(frame_buttons, text="✂️ Scissors", bg="#ef5350", command=lambda: play("Scissors"), **btn_style).grid(row=0, column=2, padx=10)

# Display user and computer choices
label_user_choice = tk.Label(root, text="🧍 You chose: —", font=("Arial", 12), bg="#e3f2fd")
label_user_choice.pack(pady=5)

label_computer_choice = tk.Label(root, text="💻 Computer chose: —", font=("Arial", 12), bg="#e3f2fd")
label_computer_choice.pack(pady=5)

# Result label
label_result = tk.Label(root, text="Make your move!", font=("Arial", 14, "bold"), bg="#bbdefb", width=30, height=2, relief="ridge")
label_result.pack(pady=15)

# Score label
label_score = tk.Label(root, text="🏆 Score: You 0 - 0 Computer", font=("Arial", 12, "bold"), bg="#e3f2fd", fg="#0d47a1")
label_score.pack(pady=10)

# Buttons for reset and exit
frame_bottom = tk.Frame(root, bg="#e3f2fd")
frame_bottom.pack(pady=10)

tk.Button(frame_bottom, text="🔁 Play Again", bg="#64b5f6", fg="white", font=("Arial", 10, "bold"), command=reset_game).grid(row=0, column=0, padx=10)
tk.Button(frame_bottom, text="🚪 Exit Game", bg="#f44336", fg="white", font=("Arial", 10, "bold"), command=root.destroy).grid(row=0, column=1, padx=10)

# Footer
tk.Label(root, text="Developed by Sujju 💙", font=("Arial", 9, "italic"), bg="#e3f2fd", fg="#1565c0").pack(side="bottom", pady=5)

# Run the app
root.mainloop()
