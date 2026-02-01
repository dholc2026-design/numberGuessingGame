#generate a random number between 1 and 100
# loop until the user guesses the number
# #ask the user to guess the number
#if the guess is too high, tell the user to guess lower
#if the guess is too low, tell the user to guess higher
#if the guess is correct, tell the user they won and exit the program

import random
print("Welcome to the number guessing game!")
print("I'm thinking of a number between 1 and 100.")
print("guess the number.")
number_to_guess = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))
        if guess < number_to_guess:
            print("Too low")
        elif guess > number_to_guess:
            print("Too high")
        else:
            print("You won")
            break
    except ValueError:
        print("Please enter a valid number")
        
