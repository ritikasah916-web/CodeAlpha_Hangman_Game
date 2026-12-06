# ==================================
# CodeAlpha Internship
# Project 1: Hangman Game
# ==================================

import random

# Predefined words
words = ["python", "computer", "college", "program", "coding"]


def play_game():
    """Run one round of Hangman."""
    secret_word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("================================")
    print("        HANGMAN GAME")
    print("================================")
    print("Welcome to Hangman Game!")
    print("Guess the hidden word, one letter at a time (A-Z).")
    print("You have 6 incorrect attempts.")

    while attempts > 0:
        # Show the letters found so far and the hidden word.
        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        correct_letters = [
            letter for letter in guessed_letters if letter in secret_word
        ]

        print("\nWord:", display_word)
        print(
            "Correctly guessed letters:",
            " ".join(correct_letters) if correct_letters else "none",
        )
        print("Remaining attempts:", attempts)

        # Check for a win before asking for another guess.
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
            print("Please enter one letter from A to Z.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            attempts -= 1
            print("Wrong guess!")

    if attempts == 0:
        print("\nGame Over!")
        print("Remaining attempts:", attempts)
        print("The correct word was:", secret_word)

    print("\nThanks for playing Hangman Game!")


if __name__ == "__main__":
    play_game()