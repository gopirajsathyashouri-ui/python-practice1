import random

while True:
    play = input("Roll the dice? (yes/no): ")

    if play == "yes":
        dice = random.randint(1, 6)
        print("Dice rolled:", dice)

    elif play == "no":
        print("Game over!")
        break

    else:
        print("Invalid input")