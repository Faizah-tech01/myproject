import random

hangman_stages = [r'''
  +---+
  |   |
      |
      |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
========='''
]

words = ['good', 'bad', 'ugly']
word = random.choice(words)

display = ["_"] * len(word)
lives = len(hangman_stages) - 1
guessed_letters = set()

print("Can You Guess The Word ?")
print(hangman_stages[0])
print(" ".join(display))

while "_" in display and lives > 0:
    guess = input("Please guess a letter: ").lower()

    # input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.add(guess)

    if guess in word:
        for i, letter in enumerate(word):
            if letter == guess:
                display[i] = guess
    else:
        lives -= 1
        print(hangman_stages[len(hangman_stages) - lives - 1])

    print(" ".join(display))
    print(f"Lives left: {lives}")

if lives == 0:
    print("\nYOU LOSE!")
    print(f"The word was: {word}")
else:
    print("\n********")
    print("YOU WIN!")
    print("********")
