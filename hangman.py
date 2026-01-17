import random

# list of words for the game
words = ["apple", "banana", "grape", "orange", "mango"]

# choose a random word
secret_word = random.choice(words)

# create blanks for the word
display = []
for letter in secret_word:
    display.append("_")

# number of allowed wrong guesses
wrong_guesses = 0
max_guesses = 6

print("Welcome to the Hangman Game!")
print("The word has", len(secret_word), "letters.")

# game loop
while wrong_guesses < max_guesses and "_" in display:
    print("\nWord to guess:")
    print(" ".join(display))

    guess = input("Guess a letter: ").lower()

    # check if guessed letter is in the word
    if guess in secret_word:
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                display[index] = guess
        print("Good guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining guesses:", max_guesses - wrong_guesses)

# final result
if "_" not in display:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nGame over! The word was:", secret_word)
