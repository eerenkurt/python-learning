import random

def main():
    count = int(input("How many dice? "))
    total = 0
    for i in range(1, count+1): 
        die = roll_die()
        total += die 
        print(f'Die {i}: {die}')
    print(f'Total: {total}')

    messages = ["Lucky!", "Nice roll!", "Jackpot!"]
    
    if total > 15:
        message = random.choice(messages)
        print(message)


def roll_die():
    result = random.randint(1, 6) 
    return result

main()