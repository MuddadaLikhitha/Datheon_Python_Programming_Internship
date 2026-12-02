
import random

HANGMAN_STAGES = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]


# Load words from the English words file
def load_words():
    with open("words.txt", "r", encoding="utf-8") as file:
        words = [
            word.strip().upper()
            for word in file
            if word.strip().isalpha() and 4 <= len(word.strip()) <= 12
        ]
    return words


words = load_words()

while True:

    # Select a random secret word
    secret_word = random.choice(words)

    # Game variables
    guessed_letters = set()
    max_attempts = 6
    wrong_guesses = 0

    print("=" * 35)
    print("       WELCOME TO HANGMAN")
    print("=" * 35)

    while wrong_guesses < max_attempts:

        print(HANGMAN_STAGES[wrong_guesses])

        hidden_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print("\nWord:", hidden_word)
        print("Guessed letters:", sorted(guessed_letters))
        print("Remaining attempts:", max_attempts - wrong_guesses)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCONGRATULATIONS! YOU WON!")
            print("Secret word:", secret_word)
            break

        guess = input("\nGuess a letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter only one alphabet.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    else:
        print("\nGAME OVER! YOU LOST!")
        print("The correct word was:", secret_word)

    play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

    if play_again == "yes":
        print("\nStarting a new game!")
    else:
        print("Thanks for playing!")
        break