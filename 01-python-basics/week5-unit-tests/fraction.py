def main():
    fraction = input("Fraction: ")
    print(f"{to_percent(fraction)}%")


def to_percent(fraction):
    x, y = fraction.split("/")
    return round(int(x) / int(y) * 100)


if __name__ == "__main__":
    main()
