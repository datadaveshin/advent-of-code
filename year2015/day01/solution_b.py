"""Year 2015 Day 07a"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input.txt"

def read_input(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.read().strip()
        return lines

def calculate_index(string):
    value = 0
    for count, character in enumerate(string, start=1):
        if character == "(":
            value += 1
        else:
            value -= 1
        if value == -1:
            return count
    return None


def main():
    print("Running year 15 day 01a")
    content = read_input(input_file)
    floor = calculate_index(content)
    print(floor)

if __name__ == "__main__":
    main()
