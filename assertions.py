"""Functions used to run tests"""

def assert_equality(submitted, expected, message):
    """Tests Simple Equality"""
    if submitted == expected:
        print("PASS:", message)
    else:
        print(f"FAIL: {message}: EXPECTED: {expected}, RECEIVED: {submitted}")


def assert_is_int(submitted, message):
    "Tests if supplied value is an int"
    if isinstance(submitted, int):
        print("PASS:", message)
    else:
        print(
            f"FAIL: {message}: EXPECTED: {submitted} to be an integer, "
            f"RECEIVED: {type(submitted)}"
        )

def assert_is_string(submitted, message):
    """Tests if supplied value is a string"""
    if isinstance(submitted, str):
        print("PASS:", message)
    else:
        print(
            f"FAIL: {message}: EXPECTED: {submitted} to be a string, "
            f"RECEIVED: {type(submitted)}"
        )
