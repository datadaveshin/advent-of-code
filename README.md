# Advent of Code Solutions

A collection of my solutions to [Advent of Code](https://adventofcode.com/) programming challenges from various years.

The primary objectives of this repository are to practice programming, explore different approaches to problem-solving, and keep a record of my solutions over time.

The repository is initially set up for Python, but solutions in Ruby, JavaScript, shell scripting, and other languages may be added. Some problems may have implementations in multiple languages as an exercise in porting code and exploring language-specific approaches.

## Project Structure

Solutions are organized by year and day. Each day has its own directory containing its solutions, tests, input files, and optional planning notes.

The general directory structure is:

```text
advent-of-code/
├── .gitignore
├── README.md
├── assertions.py
├── .venv/
├── year2015/
│   ├── __init__.py
│   ├── day01/
│   │   ├── __init__.py
│   │   ├── input.txt
│   │   ├── input_test.txt
│   │   ├── solution_a.py
│   │   ├── solution_a.rb
│   │   ├── solution_b.py
│   │   ├── tests_a.py
│   │   └── tests_b.py
│   └── day07/
│       ├── __init__.py
│       ├── input.txt
│       ├── input_test.txt
│       ├── solution_a.py
│       ├── tests_a.py
│       └── plan.md
└── year2024/
    ├── __init__.py
    └── day01/
        ├── input.txt
        ├── solution_a.js
        └── solution_a.sh
```

This is a general example. Not every day will necessarily contain all of these files.

Personal puzzle inputs (`input.txt`) and the Python virtual environment (`.venv/`) are excluded from version control.

## Python Setup

Python 3 is required to run the Python solutions and tests.

If you use a Python version manager such as `pyenv`, optionally select your preferred installed Python version before creating the virtual environment.

From the root directory of the repository, create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

There are currently no external Python packages required.

The virtual environment only needs to be created once, but it should be activated when starting a new terminal session.

To deactivate it:

```bash
deactivate
```

## Running Python Solutions

Python solutions should be run as modules from the root directory of the repository.

For example, to run the solution for Day 7, Part A, of Advent of Code 2015:

```bash
python3 -m year2015.day07.solution_a
```

To run its associated tests:

```bash
python3 -m year2015.day07.tests_a
```

The general command format is:

```bash
python3 -m yearYYYY.dayDD.solution_a
python3 -m yearYYYY.dayDD.tests_a
```

Running the files as modules allows them to import shared utilities and other modules within the repository without modifying Python's import path.

## Testing

One of the secondary objectives of this repository is to demonstrate how a simple, hand-written test suite can be created without installing additional testing frameworks such as pytest.

The shared `assertions.py` module contains reusable assertion functions for testing things such as:

- Equality between actual and expected results.
- Whether a returned value is an integer.
- Whether a returned value is a string.

These functions print a `PASS` or `FAIL` message based on the results of each test.

This provides a simple testing skeleton that can be reused for different programming challenges.

### Example Solution Module

A basic `solution_a.py` module might look like this:

```python
"""Example solution module."""


def multiply(a, b):
    return a * b


def main():
    return multiply(3, 5)


if __name__ == "__main__":
    main()
```

The `if __name__ == "__main__":` block allows the module to be executed directly without automatically running `main()` when the module is imported by another module.

### Example Test Module

The corresponding `tests_a.py` module might look like this:

```python
"""Tests for solution_a.py."""

from assertions import assert_equality, assert_is_int

from . import solution_a


def main():
    print("### BEGINNING TESTS ###")

    # Test an individual function
    assert_equality(
        solution_a.multiply(3, 4),
        12,
        "Test multiplication"
    )

    # Test the return value of a function
    assert_is_int(
        solution_a.multiply(3, 4),
        "Test return type"
    )

    # Test the main function
    assert_equality(
        solution_a.main(),
        15,
        "Test main function"
    )

    print("### END TESTS ###")


if __name__ == "__main__":
    main()
```

An equality assertion takes three arguments:

1. The actual result returned by the function being tested.
2. The expected result.
3. A descriptive message identifying the test.

As a solution is developed, additional tests can be added to verify individual functions and the overall solution.

Running these tests after making changes can help identify bugs and ensure that previously working functionality has not been broken.

Some test modules may also contain intentionally failing assertions to demonstrate how the testing system works.

This is intentionally a lightweight testing system for programming practice, rather than a replacement for a full-featured testing framework.

## Puzzle Input Files

In accordance with the [Advent of Code guidelines](https://adventofcode.com/about), official puzzle descriptions and personal puzzle inputs are not included in this repository.

To run a solution against your own puzzle input:

1. Obtain your personal input from the Advent of Code website.
2. Save it as `input.txt` in the corresponding year and day directory.
3. Run the appropriate solution.

The `.gitignore` file excludes files named `input.txt` throughout the repository.

Files named `input_test.txt`, where included, contain independently created test data used to verify solutions and explore additional test cases.

## Other Programming Languages

Solutions in other programming languages may be stored alongside the Python implementations, using the appropriate file extensions.

For example:

```bash
# Ruby
ruby year2015/day01/solution_a.rb

# JavaScript
node year2024/day01/solution_a.js

# Bash
bash year2024/day01/solution_a.sh
```

Additional language-specific setup instructions may be added as needed.

## Spoiler Warning

This repository may contain complete solutions, partial solutions, planning documents, and other notes related to Advent of Code challenges.

Files such as `plan.md` may contain ideas, algorithms, or approaches to solving a problem.

If you are working through the challenges yourself, be careful about reading these files before completing your own solution.

## About Advent of Code

Advent of Code is an annual collection of programming puzzles created by Eric Wastl.

Visit [adventofcode.com](https://adventofcode.com/) to participate, read the original challenges, and obtain your own puzzle inputs.

This repository is an independent personal project and is not affiliated with Advent of Code.
