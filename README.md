# Hangman Game

A beginner-friendly, text-based Hangman game built with Python for CodeAlpha
Internship Project 1. The game uses console input and output only.

## Features

- Randomly selects from five predefined words.
- Allows up to six incorrect guesses.
- Shows the hidden word, correctly guessed letters, and remaining attempts.
- Accepts uppercase or lowercase letters.
- Rejects invalid and repeated guesses without using an attempt.
- Announces a win or reveals the word after a loss.
- Uses only Python's standard library.

## Requirements

- Python 3

No third-party packages are needed.

## Run the game

Open a terminal in this project folder and run:

```text
python hangman.py
```

Enter one letter from A to Z at each prompt. The game ends when you uncover
the word or use all six incorrect guesses.

## Run the tests

From this project folder, run:

```text
python -m unittest discover -s tests -v
```

The tests cover winning, losing, invalid input, repeated guesses, correct and
incorrect guesses, and the five-word list.

## Screenshots

To capture a screenshot for a GitHub project page:

1. Run the game in a terminal using `python hangman.py`.
2. Play through a win or loss so the final message and result are visible.
3. Use your operating system's screenshot tool (for example, Snipping Tool on
   Windows) to capture the terminal.
4. Save the image in a `screenshots` folder in this project and add it to this
   README with Markdown, for example:

   ```markdown
   ![Hangman game result](screenshots/game-result.png)
   ```
