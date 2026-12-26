"""Command-line interface for the calculator."""

from calculator.operations import add, divide, multiply, subtract

OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def main():
    """Ask for a calculation and print the result.

    Returns 0 if the calculation worked and 1 if the input was not valid.
    """
    try:
        first = float(input("Enter the first number: "))
        symbol = input("Choose an operation (+, -, *, /): ").strip()
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return 1

    if symbol not in OPERATIONS:
        print("Unknown operation. Please choose +, -, * or /.")
        return 1

    try:
        result = OPERATIONS[symbol](first, second)
    except ZeroDivisionError:
        print("Cannot divide by zero. Please enter a non-zero second number.")
        return 1

    print(f"{first} {symbol} {second} = {result}")
    return 0
