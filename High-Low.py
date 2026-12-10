# Made by Minesian. Github: https://github.com/Minesian
import random as rd

# the game
def high_low():

# variables
    ni = rd.randint(1,9)
    nr = rd.randint(1, 9)
    guess = input(f"Is the number higher or lower than {ni}? (H/L): ").upper()

    if guess != "H" and guess != "L":
        print("Invalid input. Enter 'H' or 'L'.")

    elif guess == "H" and nr > ni or guess == "L" and nr < ni:
        print(f"You win. the number was {nr}")

    elif nr == ni:
        print(f"The number was the same.")

    else:
        print(f"You lose. the number was {nr}")

#redo
running = True

while running:

    high_low()

    while True:
        again = input("Replay? (y/n): ")
        if again == "y":
            break

        if again == "n":
            running = False
            print("Done.")
            break

        else:  
            print("Invalid input. Please enter 'y' or 'n'.")
