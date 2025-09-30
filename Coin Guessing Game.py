import random

Start = 0
GuessCoin = 5
ActualCoin = 6

def TriggerPhrase():
    global Start
    while True:
        Prompt = input("When you're ready to begin the game, type 'H/T' to start: ")
        if Prompt == 'H/T':
            Start = 1
            break
        else:
            print("Invalid input, try again.")

def Guess():
    global GuessCoin, ActualCoin
    print("Enter 0 for tails, 1 for heads.")
    while True:
        try:
            GuessCoin = int(input('Heads or tails? '))
            if GuessCoin not in (0, 1):
                print("Only 0 or 1 allowed.")
                continue
            break
        except ValueError:
            print("Please enter a number (0 or 1).")

    ActualCoin = random.randrange(0, 2)
    if GuessCoin == ActualCoin:
        if GuessCoin == 0:
            print("Correct, it was tails!")
        else:
            print("Correct, it was heads!")
    else:
        if ActualCoin == 0:
            print("Incorrect. The answer was tails.")
        else:
            print("Incorrect. The answer was heads.")

# Run game
TriggerPhrase()
while Start == 1:
    Guess()
    again = input("Play again? (y/n): ").lower()
    if again != 'y':
        break
