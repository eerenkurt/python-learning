import sys
import random

characters = "abcdefghijklmnopqrstuvwxyz0123456789"

def main():
    
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 04_password_generator.py LENGTH")

    try:
        length = int(sys.argv[1])
    except ValueError:
        sys.exit("Length must be a number")

    if length < 4:
        sys.exit("Length must be at least 4")
        
    print(f'Password: {generate_password(length)}')

def generate_password(length):
    password = ""

    for _ in range(length):
        password += random.choice(karakterler)

    return password


main()