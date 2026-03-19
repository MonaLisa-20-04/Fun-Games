import random

def play_hangman(words):
    word = random.choice(words)
    print("Guess the characters: ")

    guesses = ''
    turns = 12

    while turns > 0:
        failed = 0

        for char in word:
            if char in guesses:
                print(char , end=' ')
            else:
                print('_',end=' ')
                failed += 1

        if failed == 0:
            print()
            print('You win! ;)')
            print("The word is: ", word)
            break

        print()
        guess = input("Guess a character: ")
        guesses += guess

        if guess not in word:
            turns -= 1
            print("Wrong")
            print("You have", turns, 'more guesses')
        
        if turns == 0:
            print("You lose. :(")
            print("The word was", word)
            break

def words_choice():
    # words = ['house','car']
    words = ['cat','afford','water','rainbow'
             ,'rain','pizza','house','lion'
             ,'sun','king','queen','jargon','ink'
             ,'paper','open','out','computer'
             ,'ninja','python','qualify','bowl'
             ,'baseball','fish','great','vehicle']
    
    play_hangman(words)

while True:
    words_choice()
    play_again = input("Wanna play again? (y/n): ").lower()
    if play_again != 'y':
        break