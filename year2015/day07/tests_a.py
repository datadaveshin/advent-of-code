""" This is where you write your tests, so put your test assertions here """

from pathlib import Path

from assertions import assert_equality, assert_is_int, assert_is_string
from . import solution_a

# Data
BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input_test.txt"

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


# TESTS GO HERE
def main():
    print("#######################")
    print("#   BEGINNING TESTS   #")
    print("#######################")

    # TESTS FOR CIRCUIT CLASS
    # TEST reading the data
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

    assert_equality(solution_a.Circuit(input_file).read_contents(),
                    expected_input_list,
                    "Method `read_contents()` returns a list representaion of the input file"
    )

    # TEST building the specifications list
    expected_specifcation = expected_input_list

    circuit = solution_a.Circuit(input_file)
    assert_equality(
        circuit.specifications,
        expected_specifcation,
        "Attribute `specifications` is a list where each element represents a line of the input file"
    )

    # TEST number of expected gates
    circuit = solution_a.Circuit(input_file)

    assert_equality(
        circuit.num_expected,
        8,
        "Attribute `num_expected` to equal 8"
    )
    assert_is_int(
        circuit.num_expected,
        "Attribute `num_expected` should be an integer"
    )

    # TEST number of completed gates
    circuit = solution_a.Circuit(input_file)

    assert_equality(
        circuit.num_completed,
        0,
        "Attribute `num_completed` should intially be equal to 0"
    )
    assert_is_int(
        circuit.num_completed,
        "Attribute `num_completed` should be an integer"
    )

    # TESTS FOR GATE
    # TEST for converting numerical input to integers
    assert_equality(
        solution_a.Gate.numerical_str_to_int("5"),
        5,
        "Method `numerical_str_to_int()` should convert string '5', to integer 5"
    )
    assert_equality(
        solution_a.Gate.numerical_str_to_int("x"),
        "x",
        "Method `numerical_str_to_int()` should convert the string or throw an error"
    )

    # Test for parsing specifications
    gate = solution_a.Gate("123 -> x")
    gate.parse_specification()
    assert_equality(
        gate.gate,
        {'operator': 'DIRECT', 'input': 123, 'output': None, 'completed': False},
        "Method `parse_specification()` should make a dict for a direct gate"
    )

    print("\n###################")
    print("#    END TESTS    #")
    print("###################")

if __name__ == "__main__":
    main()
