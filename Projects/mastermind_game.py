import random

num = random.randrange(1000,10000)
n = int(input("Guess the 4 digit number: "))

if(n == num):
    print("You guessed in 1 try! You are the mastermind.")

else:
    ctr = 1
    while(n != num):
        count = 0

        num_str = str(num)
        n_str = str(n)

        correct = ['X']*4
        for i in range(0,4):
            if(n_str[i] == num_str[i]):
                count += 1
                correct[i] = n_str[i]
        if(count == 0):
            print("None of the numbers in your input match.")
        else:
            print(f"Not the number. But you got {count} digit(s) right.")
            print("".join(correct))
        print()
        n = int(input("Enter your next choice of numbers: "))
        ctr += 1

print(f"You took {ctr} tries to become mastermind.")