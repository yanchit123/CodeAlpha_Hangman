import random


words = ["python", "coding", "intern", "program", "hangman"]
word = random.choice(words)

guessed_letters = []
attempts = 6

print(" Welcome to Hangman Game🕹️!")
print("_ " * len(word))

while attempts > 0:
    guess = input("\nGuess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print(" Correct guess!")
    else:
        attempts -= 1
        print(f" Wrong guess ❌. Attempts left: {attempts}")

    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print(display_word.strip())

    if "_" not in display_word:
        print("\n Congratulations 🎉. You guessed the word:", word)
        break
else:
    print("\n Game Over. The word was:", word)
