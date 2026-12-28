""" This is where you write your tests, so put your test assertions here """

from pathlib import Path

from assertions import assert_equality, assert_is_int, assert_is_string

from . import solution_a

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input_test.txt"

def main():
    print("#######################")
    print("#   BEGINNING TESTS   #")
    print("#######################")

    # SOLUTION TESTS
    print("\n### SOLUTION TESTS ###")

    # Test an individual functions from solution_a.py
    assert_equality(solution_a.multiply(3, 4), 12, "Test multiply() is being imported from solution_a.py")

    assert_equality(solution_a.read_input(input_file), ["6", "7"], "Test read_input() returns a list of the contents in the input file")

    # Test the actual solution_a.py program being called by main
    assert_equality(solution_a.main(), 42, "Test if main is being imported from solution_a.py and ran")

    # Test equality of a dictionary by scrambling the key:value pairs within the dictionary
    output_original = {
        "d": 72,
        "e": 507,
        "f": 492,
        "g": 114,
        "h": 65412,
        "i": 65079,
        "x": 123,
        "y": 456
    }

    output_shifted = {
        "x": 123,
        "d": 72,
        "f": 492,
        "e": 507,
        "h": 65412,
        "g": 114,
        "y": 456,
        "i": 65079,
    }

    assert_equality(output_original, output_shifted, "Tests two sets of problem 7 output, the original and a version with items shifted")

    # ORIGINAL PASSING TESTS
    print("\n### TESTS THAT SHOULD PASS ###")
    assert_is_int(5, "Test int 5")
    assert_is_string("Cow", "Test if 'cow' is a string")

    # FAILING TEST EXAMPLES
    print("\n### TESTS THAT SHOULD FAIL ###")
    assert_is_int("5", "Test if string '5' is an int")
    assert_is_string(42, "Test if 42 is a string")

    print("\n###################")
    print("#    END TESTS    #")
    print("###################")

if __name__ == "__main__":
    main()
