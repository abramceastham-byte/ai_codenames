#!/usr/bin/env python3
"""random_bot spymaster: a baseline to test against. Gives a random legal
clue with count 1, ignoring the board entirely."""
import json
import random
import sys

CLUE_WORDS = [
    "animal", "bright", "city", "cold", "country", "dark", "fast", "food",
    "game", "history", "house", "light", "loud", "metal", "money", "music",
    "nature", "ocean", "old", "power", "quiet", "science", "sharp", "small",
    "sport", "story", "travel", "weather", "work", "yellow",
]


def is_legal(clue, board):
    """A clue can't contain, or be contained in, any unrevealed board word."""
    return not any(
        not c["revealed"] and (clue in c["word"] or c["word"] in clue) for c in board
    )


def main():
    board = json.load(sys.stdin)["board"]
    clue = random.choice([w for w in CLUE_WORDS if is_legal(w, board)])
    json.dump({"clue": clue, "count": 1}, sys.stdout)


if __name__ == "__main__":
    main()
