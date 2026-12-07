import random


def display_word(secret_word, guessed_letters):
    """Show guessed letters and hide the letters not guessed yet."""
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    return display.strip()


def play_hangman():
    words = ["PYTHON", "APPLE", "COMPUTER", "LAPTOP", "PROGRAM"]

    secret_word = random.choice(words)

    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6

    print("=" * 35)
    print("          HANGMAN GAME")
    print("=" * 35)
    print("Guess the secret word one letter at a time.")
    print("You can make 6 incorrect guesses.")
    print()

    while incorrect_guesses < max_incorrect_guesses:
        print("Word:", display_word(secret_word, guessed_letters))
        print("Incorrect guesses:", incorrect_guesses, "out of", max_incorrect_guesses)

        if guessed_letters:
            print("Letters already guessed:", ", ".join(guessed_letters))
        else:
            print("Letters already guessed: None")

        guess = input("Enter one letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one alphabet letter only.")
            print()
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            print()
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            incorrect_guesses += 1
            print("Sorry, that letter is not in the word.")

        print()

        all_letters_guessed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                all_letters_guessed = False
                break

        if all_letters_guessed:
            print("Word:", display_word(secret_word, guessed_letters))
            print("Congratulations! You guessed the word correctly.")
            print("You won the game!")
            return

    print("You have used all 6 incorrect guesses.")
    print("The secret word was:", secret_word)
    print("Better luck next time!")


if __name__ == "__main__":
    play_hangman()
