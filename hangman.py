import random
# List of five words for the Hangman Game
words = ["television", "novel", "computer", "college", "party"]

# Select a random word
secret_word = random.choice(words)

# Game variables
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN   ")
print("================================")

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses)
    print("Attempts remaining:", max_attempts - wrong_guesses)

    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing!")
