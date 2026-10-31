
import random

CHOICES = ["rock", "paper", "scissors"]


def get_result(player, computer):

    if player == computer:
        return "Draw"

    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        return "Player wins"

    else:
        return "Computer wins"


class Game:

    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds = 0

    def play_round(self, player):

        player = player.strip().lower()
        if player not in CHOICES:
            return {"error": "Invalid choice"}

        computer = random.choice(CHOICES)

        result = get_result(player, computer)

        if result == "Player wins":
            self.player_score += 1

        elif result == "Computer wins":
            self.computer_score += 1

        self.rounds += 1

        return {
            "player": player,
            "computer": computer,
            "result": result,
            "player_score": self.player_score,
            "computer_score": self.computer_score,
            "rounds": self.rounds
        }

    def reset(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds = 0


if __name__ == "__main__":

    game = Game()

    while True:
        choice = input(
            "Choose rock, paper, scissors or quit: "
        ).strip().lower()

        if choice == "quit":
            break

        response = game.play_round(choice)

        if "error" in response:
            print(response["error"])
            continue

        print("You:", response["player"])
        print("Computer:", response["computer"])
        print("Result:", response["result"])

        print(
            f"Score: You {response['player_score']} - "
            f"Computer {response['computer_score']}"
        )

    print("Game ended!")
