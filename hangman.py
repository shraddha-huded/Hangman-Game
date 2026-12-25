pythimport random

# Predefined list of exactly 5 words
words = ["python", "coding", "school", "garden", "window"]

# Randomly select one word from the list
secret_word = random.choice(words)

# Create a list of underscores to represent the hidden letters
hidden_word = ["_"] * len(secret_word)

# Keep track of letters the player has already guessed
guessed_letters = []

# Set the maximum number of incorrect guesses allowed
attempts_left = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have", attempts_left, "incorrect guesses allowed.")

# Main game loop: continues until the player wins or runs out of attempts
while attempts_left > 0 and "_" in hidden_word:
    # Display the current progress and remaining attempts
    print("\nWord:", " ".join(hidden_word))
    print("Remaining attempts:", attempts_left)

    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    # Get a letter from the player and convert it to lowercase
    guess = input("Enter a letter: ").strip().lower()

    # Check that the input is a single alphabetic letter
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter (a-z).")
        continue

    # Prevent the player from entering the same letter repeatedly
    if guess in guessed_letters:
        print("You already guessed '" + guess + "'. Try a different letter.")
        continue

    # Add the new guessed letter to the list
    guessed_letters.append(guess)

    # Check if the guessed letter is in the secret word
    if guess in secret_word:
        print("Good guess! '" + guess + "' is in the word.")

        # Reveal the guessed letter in all matching positions
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                hidden_word[i] = guess
    else:
        # Reduce remaining attempts for an incorrect guess
        attempts_left -= 1
        print("Wrong guess! '" + guess + "' is not in the word.")

# Display the final win or lose message after the loop ends
if "_" not in hidden_word:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nGame Over! You ran out of attempts.")
    print("The correct word was:", secret_word)
