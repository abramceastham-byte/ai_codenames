#!/usr/bin/env python3
"""random_bot operative: a baseline to test against. Ignores the clue and
guesses one random unrevealed word."""
import json
import random
import sys


def main():
    board = json.load(sys.stdin)["board"]
    unrevealed = [c["word"] for c in board if not c["revealed"]]
    json.dump({"guesses": [random.choice(unrevealed)]}, sys.stdout)


if __name__ == "__main__":
    main()
