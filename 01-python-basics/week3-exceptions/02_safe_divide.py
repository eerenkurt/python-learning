def main():
    num1 = get_int("first number: ")
    num2 = get_int("second number: ")

    try:
        div = num1 / num2 
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print(div) 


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