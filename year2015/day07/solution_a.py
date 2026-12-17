# import os.path as path

# from typing_extensions import Concatenate

INPUT_FILE = "/Users/dave/CodeChallenges/advent-of-code/year2015/day07/input_test.txt"

def parse_gates(data):
    for gate in data:
        print(gate)

class Circuit:
    def __init__(self, file_contents):
        self.file_contents = file_contents
        self.gates = {}
        self.output = {}

    def parse_contents(self):
        for content in self.file_contents:
            print(content)

    def build_gates_table(self):
        for content in self.file_contents:
            split = content.split(">")
            gate = split[1].strip()
            self.output[gate] = None


def read_contents(test_file):
    """Read contents"""
    with open(test_file) as f:
      lines = f.readlines()
      return [line.strip() for line in lines]


def main():
    """Main function to test the test suites ability to test the module."""

    print("Running day07/solution_a.py main()")

    contents = read_contents(INPUT_FILE)

    circuit = Circuit(contents)
    circuit.build_gates_table()
    # output = data.output

if __name__ == "__main__":
    main()
