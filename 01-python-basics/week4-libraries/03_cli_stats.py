import sys
import statistics

def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python 03_cli_stats.py <numbers...>")

    numbers = []

    for i in sys.argv[1:]:
        try:
            numbers.append(float(i))
        except ValueError:
            sys.exit(f'Not a number: {i}')

    print(f'Numbers: {numbers}')
    print(f'Mean: {statistics.mean(numbers)}')
    print(f'Median: {statistics.median(numbers)}')

main()