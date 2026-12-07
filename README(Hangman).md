# Hangman Game

A simple text based Hangman game made in Python for Task 1 of the CodeAlpha Python Programming Internship.

## Objective
Make a console Hangman game where the player guesses a word one letter at a time.

## Features
- 5 predefined words, one is picked randomly
- Hidden letters shown as underscores
- Maximum of 6 wrong guesses
- Win and lose messages (the word is shown when you lose)
- Input checking: empty input, numbers, symbols, more than one letter, repeated letters, capital letters and extra spaces are all handled
- Invalid input does not count as a wrong guess
- Option to play again

## Python Concepts Used
- `random` module (`random.choice`)
- `while` loops
- `if` / `elif` / `else`
- strings (`strip`, `lower`, `isalpha`)
- lists
- functions

## Requirements
- Python 3 (no extra libraries needed)

## How to Run
1. Download or clone this repository
2. Open a terminal / command prompt in the project folder
3. Run:

```
python Task_1_Hangman_Game.py
```

## Example Gameplay
```
=== HANGMAN ===
The word has 6 letters.
You can make 6 wrong guesses.

_ _ _ _ _ _
Wrong guesses: 0 / 6
Letters used:
Guess a letter: p
Good guess! p is in the word.

p _ _ _ _ _
Wrong guesses: 0 / 6
Letters used: p
Guess a letter: 5
Only letters are allowed (no numbers or symbols).
Guess a letter: z
Sorry, z is not in the word.
```

## Testing
I tested the game by running it with different inputs (correct letter, wrong letter, repeated letter, empty input, number, symbol, multiple letters, capital letter, winning and losing). See the table below.

| No. | Test | Input | Expected | Result |
|-----|------|-------|----------|--------|
| 1 | Correct letter | letter in word | letter revealed | Pass |
| 2 | Wrong letter | letter not in word | wrong count +1 | Pass |
| 3 | Repeated letter | same letter twice | message, no penalty | Pass |
| 4 | Empty input | (just Enter) | message, no penalty | Pass |
| 5 | Number | 5 | message, no penalty | Pass |
| 6 | Symbol | @ | message, no penalty | Pass |
| 7 | Multiple letters | ab | message, no penalty | Pass |
| 8 | Capital letter / spaces | " A " | treated as "a" | Pass |
| 9 | Win | guess all letters | win message | Pass |
| 10 | Lose | 6 wrong letters | lose message + word shown | Pass |
