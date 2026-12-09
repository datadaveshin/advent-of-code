"""Dummy code to check out testing suite"""

def multiply(a, b):
    """Multiplication function for unit tests of our system"""
    if isinstance(a, int) and isinstance(b, int):
        return a * b
    else:
        return "Function requires int's"

def main():
    """Main function to test the test suites ability to test the module."""
    print("Running day00/solution_a.py main()")
    answer = multiply(3, 5)
    print(f"The answer is {answer}")
    return answer

if __name__ == "__main__":
    main()
