# TASK 1: Hangman Game

import random

def hangman():
    # Step 1: Predefined list of words
    words = ["python", "computer", "hangman", "programming", "code"]
    word = random.choice(words)   # pick a random word
    guessed_word = ["_"] * len(word)  # display underscores for each letter
    guessed_letters = []   # store already guessed letters
    attempts = 6   # limit incorrect guesses to 6

    print("Welcome to Hangman!")
    print("Guess the word:", " ".join(guessed_word))

    # Step 2: Loop until win or lose
    while attempts > 0 and "_" in guessed_word:
        guess = input("Enter a letter: ").lower()

        # Validation: already guessed
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Step 3: Check guess
        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
            print("Good guess:", " ".join(guessed_word))
        else:
            attempts -= 1
            print("Wrong guess! Attempts left:", attempts)

    # Step 4: End of game
    if "_" not in guessed_word:
        print("Congratulations! You guessed the word:", word)
    else:
        print("Game Over! The word was:", word)

# Run the game
hangman()
