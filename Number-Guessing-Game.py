# Number Guessing Game

import random

number = random.randint(1, 100)

attempts = 0

print("===== NUMBER GUESSING GAME =====")
print("Guess a number between 1 and 100!")

while True:

    guess = int(input("Enter your guess: "))

    attempts = attempts + 1

    if guess < number:
        print("Too Low! Try Again.")

    elif guess > number:
        print("Too High! Try Again.")

    else:
        print("\nCongratulations! You guessed correctly.")
        print("Correct Number:", number)
        print("Total Attempts:", attempts)
        break