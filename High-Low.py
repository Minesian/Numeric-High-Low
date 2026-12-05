import random as rd

def High_Low(ni, nr, guess):
    if guess == "H":
        if nr > ni:
            print(f"You win. The number was {nr}")
        else: print(f"You lose. The number was {nr}")
    if guess == "L":
        if nr < ni:
            print(f"You win. The number was {nr}")
        else: print(f"You lose. The number was {nr}")
    if nr == ni:
        print(f"The number was the same.")

while True:
    ni = rd.randint(1, 9)
    nr = rd.randint(1, 9)
    print(f"Is the next number Higher (H) or Lower (L) than {ni}? (Q to quit)")
    guess = input("Guess (H/L): ").upper()

    if guess == "Q":
        print("Game exited.")
        break

    High_Low(ni, nr, guess)