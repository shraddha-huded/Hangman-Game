# Task 1: Hangman Game

A simple text-based Hangman game written in Python.

## About the Game

The program randomly selects a word from a predefined list of 5 words (`python`, `coding`, `school`, `garden`, `window`) and hides its letters using underscores (`_`). The player guesses one letter at a time and has a maximum of **6 incorrect guesses** to figure out the word.

- Correctly guessed letters are revealed in all matching positions.
- Repeated guesses are rejected without reducing remaining attempts.
- Invalid inputs (empty input, numbers, symbols, or multiple letters) are rejected without reducing remaining attempts.
- The game ends with a winning message when all letters are guessed, or a losing message revealing the correct word when attempts reach `0`.

## Project Structure

- `hangman.py` – Main Python script containing the Hangman game.
- `README.md` – Project overview and instructions to run the game.

## Requirements

- Python 3 (uses only the built-in `random` module; no external libraries needed).

## How to Run

1. Open a terminal or command prompt in this folder.
2. Run the script using Python:

   ```bash
   python hangman.py
   ```

   *(On Windows, if `python` is not recognized, try `py hangman.py`.)*

3. Type one letter at a time and press **Enter** to play.
