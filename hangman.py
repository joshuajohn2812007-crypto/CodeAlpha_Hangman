import random

WORDS = ["python", "laptop", "keyboard", "internet", "program"]
MAX_WRONG = 6


def show_word(word, guessed):
    return " ".join(ch if ch in guessed else "_" for ch in word)


def play():
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("=== HANGMAN ===")
    print(f"Guess the word. You can make {MAX_WRONG} wrong guesses.\n")

    while wrong < MAX_WRONG:
        print(show_word(word, guessed))
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")
        print(f"Letters tried: {' '.join(sorted(guessed)) or '-'}")

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue
        if guess in guessed:
            print("You already tried that letter.\n")
            continue

        guessed.add(guess)

        if guess in word:
            print("Correct!\n")
        else:
            wrong += 1
            print("Wrong!\n")

        if all(ch in guessed for ch in word):
            print(f"You won! The word was '{word}'.")
            return

    print(f"Game over! The word was '{word}'.")


if __name__ == "__main__":
    play()
