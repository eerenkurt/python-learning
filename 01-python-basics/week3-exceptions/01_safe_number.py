def main():
    x = get_int("enter an integer: ")
    print(f'square is {x**2}')


def get_int(prompt):
    while True:
        try:
            x = int(input(prompt))
        except ValueError:
            print("x is not integer")
        else:
            break

    return x

main()
