# Advent of Code Solutions

A collection of my solutions to [Advent of Code](https://adventofcode.com/) programming challenges from various years.

The primary objectives of this repository are to practice programming, explore different approaches to problem-solving, and keep a record of my solutions over time.

In addition, I also wanted to make an example of how to set up a simple hand-made testing suite for working on code challenges or other projects for one of my friends. Common testing suites can be daunting, so making one of your own helps you understand how they work.

The repository is initially set up for Python, but solutions in Ruby, JavaScript, shell scripting, and other languages may be added. Some problems may have implementations in multiple languages as an exercise in porting code and exploring language-specific approaches.

## Project Structure

Solutions are organized by year and day. Each day has its own directory containing its solutions, tests, input files, and optional planning notes.

The current directory structure is:

```text
advent-of-code/
├── .gitignore
├── .venv/
├── README.md
├── assertions.py
├── run_solution
├── run_solution_example
├── run_tests
├── run_tests_example
├── year2015/
│   ├── __init__.py
│   ├── day00/
│   │   ├── __init__.py
│   │   ├── input_test.txt
│   │   ├── solution_a.py
│   │   └── tests_a.py
│   └── day07/
│       ├── __init__.py
│       ├── solution_a.py
│       └── tests_a.py
└── generate_files
```

Additional year and day directories will be added as more challenges are attempted. Solutions in other programming languages may be placed alongside the Python solutions.

Personal puzzle inputs (`input.txt`), Python cache files (`__pycache__/`), and the Python virtual environment (`.venv/`) are excluded from version control.

### Example Directory (day00)

The `year2015/day00/` directory is not an actual Advent of Code challenge. It contains example solution and test modules demonstrating how the testing system works.

It can be used as a reference when developing solutions and tests. The generate_files script provides a separate set of reusable templates for starting new challenges.

The examples demonstrate:

- Importing functions from the shared assertions module.
- Importing a solution module into a test module.
- Testing individual functions.
- Testing the return types of functions.
- Testing the solution module's `main()` function.
- Reporting passing and failing tests.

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

## Running Python Solutions and Tests

Python solutions and tests should be run as modules from the root directory of the repository.

For example, to run the example solution in `day00/`:

```bash
python3 -m year2015.day00.solution_a
```

To run its associated tests:

```bash
python3 -m year2015.day00.tests_a
```

To run the solution and tests for Day 7, Part A, of Advent of Code 2015:

```bash
python3 -m year2015.day07.solution_a
python3 -m year2015.day07.tests_a
```

The general command format is:

```bash
python3 -m yearYYYY.dayDD.solution_a
python3 -m yearYYYY.dayDD.tests_a
```

Running the files as modules allows them to import shared utilities and other modules within the repository without modifying Python's import path.

### Convenience Scripts

To avoid repeatedly typing the full module commands, two example shell scripts are provided in the root directory:

- `run_solution_example` — runs the selected day00 solution.
- `run_tests_example` — runs the selected day00 test suite.

Both scripts are initially configured to run the example modules in `year2015/day00/`, allowing you to try out the testing system before implementing an actual solution.

Please copy them to new files named `run_solution` and `run_tests`, so we can preserve the originals here.

#### run_solution

If necessary, make the scripts executable:

```bash
chmod +x run_solution_example run_tests_example
```

With the virtual environment activated, run the scripts from the root directory of the repository:

```bash
./run_solution_example
./run_tests_example
```

The example test suite contains both passing and intentionally failing tests. The failing tests are included to demonstrate how the assertion functions report failures.

When switching to another challenge, use your own copies, and simply comment out the current command and uncomment or add the appropriate command in each script.

The scripts can also be used to run solutions and tests written in other programming languages by adding the appropriate interpreter commands.

## Testing

One of the secondary objectives of this repository is to demonstrate how a simple, hand-written test suite can be created without installing additional testing frameworks such as pytest.

The shared `assertions.py` module contains reusable assertion functions for testing things such as:

- Equality between actual and expected results.
- Whether a returned value is an integer.
- Whether a returned value is a string.

These functions print a `PASS` or `FAIL` message based on the results of each test.

This provides a simple testing skeleton that can be reused for different programming challenges. See the `year2015/day00/` directory for working examples.

To further understand how testing works, add more types of comparisons to this file, or make another file such as `assertions.js` to test JavaScript. This will help you learn about how some types of data can't be compared directly... 

For example in Python, the following is truthy:
```py
>>> {"a": 1, "b": 2} == {"a": 1, "b": 2}
True
```

But not in JavaScript - so you will have to make your own Object comparison
```js
> {"a": 1, "b": 2} == {"a": 1, "b": 2}
false
````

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

Note that this example returns a value from `main()` rather than printing it. The returned value can be checked by the test suite.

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

## Starting a New Challenge

The `generate_files` script automates the creation of solution
and test modules for a new Advent of Code challenge using reusable
templates stored in the `.templates/` directory.

If necessary, make the script executable:

```bash
chmod +x generate_files
```

The script accepts two arguments:

```bash
./generate_files YEAR DAY
```

The year should contain four digits and the day should contain
two digits, including a leading zero when necessary.

For example, to start Day 8 of Advent of Code 2015, run the
following from the repository root:

```bash
./generate_files 2015 08
```

This creates the following directory and files:

```text
year2015/day08/
├── __init__.py
├── input.txt
├── input_test.txt
├── solution_a.py
├── solution_b.py
├── tests_a.py
└── tests_b.py
```

The script automatically customizes the generated module titles,
filenames, and relative imports for the selected year, day,
and problem part.

Existing files are preserved, so the script can be run again
without overwriting previously written solutions or tests.

After generating the files:

1. Obtain your personal puzzle input and save it as `input.txt`.
2. Add any independently created test data to `input_test.txt`.
3. Modify the solution modules to implement your solutions.
4. Modify the test modules to test your functions and expected results.
5. Update the commands in `run_solution` and `run_tests`.

The templates in `.templates/` can be modified to customize
the starting structure of future solutions and tests. Changes
to the templates do not affect previously generated files.

## Puzzle Input Files

In accordance with the [Advent of Code guidelines](https://adventofcode.com/about), official puzzle descriptions and personal puzzle inputs are not included in this repository.

To run a solution against your own puzzle input:

1. Obtain your personal input from the Advent of Code website.
2. Save it as `input.txt` in the corresponding year and day directory.
3. Run the appropriate solution.

The `.gitignore` file excludes files named `input.txt` throughout the repository.

Files named `input_test.txt`, where included, contain independently created test data used to verify solutions and explore additional test cases.

Official puzzle examples should not be committed to the repository.

## Other Programming Languages

Solutions in other programming languages may be stored alongside the Python implementations, using the appropriate file extensions.

For example, a day directory might eventually look like this:

```text
day01/
├── __init__.py
├── input.txt
├── input_test.txt
├── plan_a.md
├── plan_b.md
├── solution_a.py
├── solution_a.rb
├── solution_a.js
├── solution_a.sh
├── solution_b.py
├── tests_a.py
├── tests_b.py
└── tests_a.rb
```

These solutions can be run from the repository root using their respective interpreters.

```bash
# Ruby
ruby year2015/day01/solution_a.rb

# JavaScript
node year2015/day01/solution_a.js

# Bash
bash year2015/day01/solution_a.sh
```

These commands can also be added to the `run_solution` or `run_tests` scripts.

Additional language-specific setup instructions may be added as needed.

## Spoiler Warning

This repository may contain complete solutions, partial solutions, planning documents, and other notes related to Advent of Code challenges.

Files such as `plan.md` may contain ideas, algorithms, or approaches to solving a problem.

If you are working through the challenges yourself, be careful about reading these files before completing your own solution.

## About Advent of Code

Advent of Code is an annual collection of programming puzzles created by Eric Wastl.

Visit [adventofcode.com](https://adventofcode.com/) to participate, read the original challenges, and obtain your own puzzle inputs.

This repository is an independent personal project and is not affiliated with Advent of Code.
