#guessing game in Python

import random

#computer generating random number
target = random.randint(1, 50)

attempt = 7

print("Welcome to the Guessing Game!")
print("I have selected a number between 1 and 50. Can you guess it?")

for i in range(attempt):
    guess = int(input("Enter your guess: "))

    if guess < target:
        print("Too low!")
    elif guess > target:
        print("Too high!")
    else:
        print("Correct! You guessed the number")
        break
else:
    print("Better luck next time!")

