
import random

# Step 1: Predefined words
words = ["apple", "python", "table", "houses", "rivers"]

# Step 2: Select random word
word = random.choice(words)

# Step 3: Store guessed letters
guessed_letters = []

# Step 4: Set attempts
max_attempts = 6
wrong_guesses = 0

print("Welcome to Hangman!")

# Game Loop
while wrong_guesses < max_attempts:

    # Display current word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print(" \n🎉 Congratulations! You guessed the word:", word)
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")
        print("Remaining Attempts:", max_attempts - wrong_guesses)

# Lose condition
if wrong_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The word was:", word)

