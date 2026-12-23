"""Dummy code to check out testing suite"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input_test.txt"

def read_input(filename):
    with open(filename) as f:
        lines = f.readlines()
        return [line.strip() for line in lines]

def multiply(a, b):
    """Multiplication function for unit tests of our system"""
    if isinstance(a, int) and isinstance(b, int):
        return a * b
    else:
        return "Function requires int's"

def main():
    """Main function to test the test suites ability to test the module."""
    print("Running day00/solution_a.py main()")

    contents = read_input(input_file)
    value1 = int(contents[0])
    value2 = int(contents[1])

    answer = multiply(value1, value2)
    print(f"The answer is {answer}")
    return answer

if __name__ == "__main__":
    main()
