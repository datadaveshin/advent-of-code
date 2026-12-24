"""Year 2015 Day 07a"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input.txt"

def read_input(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.read().strip()
        return lines

def calculate_floor(string):
    value = 0
    for character in string:
        if character == "(":
            value += 1
        else:
            value -= 1
    return value


def main():
    print("Running year 15 day 01a")
    content = read_input(input_file)
    floor = calculate_floor(content)
    print(floor)

if __name__ == "__main__":
    main()
