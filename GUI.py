
import tkinter as tk
from game import Game

game = Game()

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("600x650")
root.configure(bg="#17172E")
root.resizable(False, False)

# Colours
BG = "#17172E"
CARD = "#252545"
PURPLE = "#A78BFA"
WHITE = "#FFFFFF"
GREEN = "#4ADE80"

# Heading
title = tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=WHITE
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Choose your move!",
    font=("Arial", 13),
    bg=BG,
    fg="#C4B5FD"
)
subtitle.pack()

# Game display card
card = tk.Frame(root, bg=CARD, padx=25, pady=25)
card.pack(pady=30, padx=30, fill="x")

# Computer choice
computer_label = tk.Label(
    card,
    text="COMPUTER CHOSE",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=PURPLE
)
computer_label.pack()

computer_choice = tk.Label(
    card,
    text="❔",
    font=("Arial", 55),
    bg=CARD,
    fg=WHITE
)
computer_choice.pack(pady=10)

# Result
result_label = tk.Label(
    card,
    text="LET'S PLAY!",
    font=("Arial", 20, "bold"),
    bg=CARD,
    fg=GREEN
)
result_label.pack(pady=10)

# Choice buttons
button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=15)

def show_choice(choice):
    # Backend calculates the round
    data = game.play_round(choice)

    if "error" in data:
        result_label.config(text=data["error"])
        return

    emojis = {
        "rock": "🪨",
        "paper": "📄",
        "scissors": "✂️"
    }

    # Display computer move
    computer_choice.config(
        text=emojis[data["computer"]]
    )

    # Display result
    result_label.config(text=data["result"])

    # Update scoreboard
    score_label.config(
        text=f"YOU: {data['player_score']}       "
             f"COMPUTER: {data['computer_score']}"
    )

choices = [
    ("🪨\nROCK", "Rock"),
    ("📄\nPAPER", "Paper"),
    ("✂️\nSCISSORS", "Scissors")
]

for symbol, choice in choices:
    button = tk.Button(
        button_frame,
        text=symbol,
        font=("Arial", 14, "bold"),
        bg=PURPLE,
        fg=BG,
        activebackground="#C4B5FD",
        width=11,
        height=3,
        relief="flat",
        cursor="hand2",
        command=lambda c=choice: show_choice(c)
    )
    button.pack(side="left", padx=7)

# Scoreboard
score_card = tk.Frame(root, bg=CARD, padx=30, pady=18)
score_card.pack(pady=20)

score_title = tk.Label(
    score_card,
    text="SCOREBOARD",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=PURPLE
)
score_title.pack()

score_label = tk.Label(
    score_card,
    text="YOU: 0       COMPUTER: 0",
    font=("Arial", 17, "bold"),
    bg=CARD,
    fg=WHITE
)
score_label.pack(pady=10)

# Reset button
def reset_game():
    game.reset()
    result_label.config(text="LET'S PLAY!")
    computer_choice.config(text="❔")
    score_label.config(text="YOU: 0       COMPUTER: 0")

reset_button = tk.Button(
    root,
    text="RESET GAME",
    font=("Arial", 12, "bold"),
    bg="#F472B6",
    fg=BG,
    relief="flat",
    padx=25,
    pady=10,
    cursor="hand2",
    command=reset_game
)
reset_button.pack(pady=10)

# Footer
footer = tk.Label(
    root,
    text="GOOD LUCK & HAVE FUN!",
    font=("Arial", 10),
    bg=BG,
    fg="#A1A1AA"
)
footer.pack(pady=15)

root.mainloop()
