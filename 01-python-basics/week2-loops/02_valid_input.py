def main():
    number = get_number()

    for num in range(1,11):
        print(f'{number} x {num} = {number * num}')

def get_number():
    while True:
        n = int(input("write your number between 1-10: "))
        if n >= 1 and n <= 10:
            return n 

main()