import random

def guessing_game(lower, upper):
    num = random.randint(lower, upper)
    ch = 7
    gc = 0

    while gc < ch:
        gc += 1
        guess = int(input("Enter your guess: "))

        if guess == num:
            print(f'correct! The number is {num}. You guessed the number in {gc} attempts.')
            return
        elif guess < num:
            print('Too low! Try higher.')
        elif guess > num:
            print('Too High! Try lower.')
        elif gc >= ch and guess != num:
            print(f'The number was {num}.Better luck next time.')

def enter_upper_lower_bound():
    print("Hi! Welcome to the Number Guessing Game.\nYou have 7 chances to guess the number. Let's start!")
    low = int(input("Enter the Lower Bound: "))
    high = int(input("Enter the Upper Bound: "))

    print(f"\nYou have 7 chances to guess the number between {low} and {high}. Let's start!")

    guessing_game(low, high)

while True:
    enter_upper_lower_bound()
    play_again = input("Wanna play again? (y/n): ")
    if play_again != 'y': 
        print("Thanks for playing!")
        break
