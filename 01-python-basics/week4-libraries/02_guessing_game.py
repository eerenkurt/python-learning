import random

def main():
    max_number = get_int("Max number? ")
    while True:        
        if max_number > 0:
            break
        else:
            print("Number must be at least 1")
            max_number = get_int("Max number? ")
        
    secret = random.randint(1,max_number)
    count = 0
    while True:
        
        guess = get_int("Guess: ")
    
        if guess > secret:
            count += 1
            print("Too high!")
        elif guess < secret:
            count += 1
            print("Too low!")
        else:
            count += 1
            print(f'Correct! You found it in {count} guesses.')
            break
        


def get_int(prompt):
    while True:
        try:
            x = int(input(prompt))
        except ValueError:
            print("input is not integer")
        else:
            break
    return x

main()