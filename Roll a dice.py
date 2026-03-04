import random

print("welcome the game of the rolling dice")

while True:
    choice = input(" press 'enter' to roll a dice or 'q' to quit: ")
    if choice == 'q':
        print(" thank you for playing")
        break
    elif choice == '':
        roll = random.randint(1,6)
        print(f" your number is {roll}")
    else:
        print("invalid input")

