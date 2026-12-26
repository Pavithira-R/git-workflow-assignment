# Using the calculator

You need Python 3.8 or newer. Nothing else has to be installed.

Run this from the main project folder:

```
python -m calculator
```

The calculator asks for a number, an operation and a second number:

```
Enter the first number: 6
Choose an operation (+, -, *, /): /
Enter the second number: 2
6.0 / 2.0 = 3.0
```

## Error messages

| Message | Reason |
|---|---|
| `Invalid input. Please enter numeric values.` | One of the numbers was not a number |
| `Unknown operation. Please choose +, -, * or /.` | The operation was not one of the four symbols |
| `Cannot divide by zero. Please enter a non-zero second number.` | The second number in a division was zero |

The program exits with code 0 when the calculation works and code 1 when it does not.
