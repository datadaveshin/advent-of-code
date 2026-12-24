""" This is where you write your tests, so put your test assertions here """

from pathlib import Path

from assertions import assert_equality

from . import solution_b

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input_test.txt"

def main():
    print("#######################")
    print("#   BEGINNING TESTS   #")
    print("#######################")

    # SOLUTION TESTS
    set_a = "(())"
    set_b = "(()(()("
    set_c = ")())())"
    set_d = "((())(()))()))))"

    assert_equality(
        solution_b.read_input(input_file),
        "))(((((",
        "Function read_input() should return string '))((((('"
    )

    assert_equality(
        solution_b.calculate_index(set_a),
        None,
        "Function calculate_index should return None"
    )

    assert_equality(
        solution_b.calculate_index(set_b),
        None,
        "Function calculate_index should return None"
    )

    assert_equality(
        solution_b.calculate_index(set_c),
        1,
        "Function calculate_index should return 1"
    )

    assert_equality(
        solution_b.calculate_index(set_d),
        13,
        "Function calculate_index should return 13"
    )

    print("\n###################")
    print("#    END TESTS    #")
    print("###################")
if __name__ == "__main__":
    main()
