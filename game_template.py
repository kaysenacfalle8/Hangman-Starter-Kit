"""
----------------------------------------
        HANGMAN GAME TEMPLATE
   (Guided - Students Fill the Logic)
----------------------------------------
"""

import random

WORDS = [
    "python", "hangman", "template",
    "computer", "science", "keyboard"
]

def setup_game():
    """
    TODO:
    - pick a random word
    - create hidden version (['_', '_', ...])
    - track guessed letters + lives
    """

    game = {
        "word": None,       # TODO: random word
        "hidden": None,     # TODO: underscores list
        "guessed": set(),
        "lives": 6
    }

    return game


def show_instructions():
    print("===== HANGMAN =====")
    print("Guess the hidden word, one letter at a time.")
    print("You have 6 lives. Good luck!\n")


def play_round(game):
    """
    TODO:
    - show word progress
    - ask for a letter
    - validate input
    - reveal letters OR subtract life
    - check win/loss
    """
    
    # TODO: print current hidden word
    # TODO: ask for a guess
    # TODO: check if guess in word
    # TODO: reveal letters
    # TODO: handle wrong guesses

    return "continue"


def main():
    game = setup_game()
    show_instructions()

    while True:
        outcome = play_round(game)
        if outcome == "quit":
            break

    print("Thanks for playing Hangman!")


if __name__ == "__main__":
    main()
