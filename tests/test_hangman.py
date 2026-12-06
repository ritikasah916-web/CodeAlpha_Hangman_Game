import contextlib
import io
import unittest
from unittest.mock import patch

import hangman


class HangmanGameTests(unittest.TestCase):
    def run_game(self, guesses):
        output = io.StringIO()
        with patch("hangman.random.choice", return_value="python"), \
                patch("builtins.input", side_effect=guesses), \
                contextlib.redirect_stdout(output):
            hangman.play_game()
        return output.getvalue()

    def test_predefined_word_list_has_exactly_five_words(self):
        self.assertEqual(len(hangman.words), 5)

    def test_winning_after_guessing_the_word(self):
        output = self.run_game(list("python"))

        self.assertIn("Congratulations! You won!", output)
        self.assertNotIn("Game Over!", output)
        self.assertIn("Correctly guessed letters: p y t h o n", output)

    def test_losing_after_six_incorrect_guesses_reveals_word(self):
        output = self.run_game(list("abcdef"))

        self.assertIn("Remaining attempts: 1", output)
        self.assertIn("Game Over!", output)
        self.assertIn("Remaining attempts: 0", output)
        self.assertIn("The correct word was: python", output)

    def test_invalid_inputs_do_not_use_attempts(self):
        output = self.run_game(["", "12", "ab", "P", "y", "t", "h", "o", "n"])

        self.assertEqual(output.count("Please enter one letter from A to Z."), 3)
        self.assertIn("Remaining attempts: 6", output)
        self.assertIn("Congratulations! You won!", output)

    def test_repeated_guess_is_rejected_without_using_attempt(self):
        output = self.run_game(["p", "P", "y", "t", "h", "o", "n"])

        self.assertIn("You already guessed this letter!", output)
        self.assertIn("Remaining attempts: 6", output)
        self.assertIn("Congratulations! You won!", output)

    def test_correct_guess_keeps_attempts_and_incorrect_guess_uses_one(self):
        output = self.run_game(["p", "z", "y", "t", "h", "o", "n"])

        self.assertIn("Correct guess!", output)
        self.assertIn("Wrong guess!", output)
        self.assertIn("Remaining attempts: 5", output)
        self.assertIn("Congratulations! You won!", output)


if __name__ == "__main__":
    unittest.main()
