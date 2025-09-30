import random

def CoinFlipGame():
    # Ask how many flips
    while True:
        try:
            flips = int(input("How many times should I flip the coin? "))
            if flips <= 0:
                print("Enter a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Counters
    heads_count = 0
    tails_count = 0

    # Flip the coin 'flips' times
    for _ in range(flips):
        result = random.randrange(0, 2)  # 0 = tails, 1 = heads
        if result == 0:
            tails_count += 1
        else:
            heads_count += 1

    # Show results
    print("Heads:", heads_count)
    print("Tails:", tails_count)

# Run game
CoinFlipGame()
