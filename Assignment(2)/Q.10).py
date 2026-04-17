#program to design a dice guessing game

import random

dice = random.randint(1, 6)
while True:
    guess = int(input("Guess the dice value (1 to 6): ")) #players input
    
    print("Dice rolled:", dice)

    #conditions
    if guess == dice:
        print(" (^_^) Correct! You guessed it right!")
    elif (guess - dice) == 1:
        print(" (-_-) So close! You were off by 1.")
    else:
        print("Wrong guess! Try again.")
        
    choice = input("\nDo you want to play again? (yes/no): ") #if user want to play agiain
    if choice == "no":
        print("Thanks for playing!")
        break

