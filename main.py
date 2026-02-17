#Write a program to generate a random integer and match it with the input given by the user?

import random

number = random.randint(1,10)
guess = int(input("Enter your guess: "))

if number == guess:
    print("That is correct! Great job!")
else:
    print("That is incorrect. Nice try!")