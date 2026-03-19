import random

def computer_move(current):
    # Smart AI trying to win
    optimal = (21 - current - 1) % 4
    if optimal == 0:
        return random.randint(1,3)
    return optimal

def play_21():
    current = 0
    print("Welcome to 21 number game!")
    print("----RULES----")
    print("- Add 1, 2, or 3 to the total each turn")
    print("- Whoever reaches 21 LOSES!")

    player_first = input("Do you wanna go first? (y/n): ") == 'y'
    is_player_turn = player_first

    while current < 21:
        print(f'\n Current total: {current}')

        if is_player_turn:
            while True:
                try:
                    choice = int(input("Your move(1, 2 or 3): "))
                    if choice in [1,2,3]:
                        if choice + current > 21:
                            print("This would exceed 21. Please choose another move.")
                            continue
                        current += choice
                        print(f'You added {choice}. New current: {current}')
                        break
                    else:
                        print("Choose from 1, 2 or 3!")
                except ValueError:
                    print("Please enter a valid number!")
        
        else:
            choice = computer_move(current)
            current += choice
            print(f'Computer added {choice}. New current: {current}')

        if current >= 21:
            print("===== Game Over =====")
            if is_player_turn:
                print("💀 YOU LOSE! You reached 21!")
                print("🎉 Computer wins!")
            else:
                print("🎉 YOU WIN! Computer reached 21!")
            break
        
        is_player_turn = not is_player_turn

while True:
    play_21()
    play_again = input("\nPlay again? (y/n): ")
    if play_again.lower() != 'y':
        print("Thanks for playing! 👋")
        break