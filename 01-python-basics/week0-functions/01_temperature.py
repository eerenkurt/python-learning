def main():
    celsius = get_float("Celsius: ")

    fahrenheit = c_to_f(celsius)
    label = describe(fahrenheit)
    print(f'{celsius}°C = {fahrenheit}°F ({label})')


def c_to_f(c):
    f = c * 9/5 + 32
    return f

def describe(f):
    if f < 50:
        return "cold" 
    elif 50 <= f <= 77:
        return "mild"
    else: 
        return "hot"

def get_float(prompt):
    while True:
        try:
            x = float(input(prompt))
        except ValueError:
            print("value is not number")
        else:
            break
    return x

main()