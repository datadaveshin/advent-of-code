""" This is where you write your tests, so put your test assertions here """

from assertions import assert_equality, assert_is_int, assert_is_string
from . import solution_a

# Data
output = {
    "x": 123,
    "d": 72,
    "f": 492,
    "e": 507,
    "h": 65412,
    "g": 114,
    "y": 456,
    "i": 65079,
}

def main():
    print("#######################")
    print("#   BEGINNING TESTS   #")
    print("#######################")

    # Test reading the data
    expected_input_list = [
        '123 -> x',
        '456 -> y',
        'x AND y -> d',
        'x OR y -> e',
        'x LSHIFT 2 -> f',
        'y RSHIFT 2 -> g',
        'NOT x -> h',
        'NOT y -> i'
    ]

    assert_equality(solution_a.read_contents("/Users/dave/CodeChallenges/advent-of-code/year2015/day07/input_test.txt"), expected_input_list, "Method `read_contents()` returns a list representaion of the input file")


    # Test building output table (dict)
    expected_table = {'x': None, 'y': None, 'd': None, 'e': None, 'f': None, 'g': None, 'h': None, 'i': None}

    contents = solution_a.read_contents(solution_a.INPUT_FILE)
    data = solution_a.Circuit(contents)
    data.build_gates_table()
    solution_output = data.output

    assert_equality(solution_output, expected_table, "Method `build_gates_table()` generates a dict with all final gates set to None")

    print("\n###################")
    print("#    END TESTS    #")
    print("###################")

if __name__ == "__main__":
    main()
