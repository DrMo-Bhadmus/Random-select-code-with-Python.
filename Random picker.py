"""Draw one player from a list of sample giveaway entries."""

from random import choice


if __name__ == "__main__":
    players = ["1", "2", "3", "4", "5"]
    winner = choice(players)
    print(f"Congratulations, player {winner}!")
