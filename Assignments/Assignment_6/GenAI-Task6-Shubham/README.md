# Assignment 6: Exception Handling

**Name:** Shubham

## Files

| File | Description |
|------|-------------|
| `exception_handling.ipynb` | Jupyter notebook with the solution. Each task is in its own labelled code cell. |
| `ss.txt` | Sample text file for testing Task 4. |
| `README.md` | This file. |

## How to run

1. Open `exception_handling.ipynb` in VS Code or Jupyter.
2. Select a Python 3 kernel.
3. Run each task cell on its own. Tasks 1, 3, 4 and 5 ask for keyboard input.

No external libraries are used.

## What each task does

### Task 1: Safe Division
- Reads a numerator and a denominator.
- Handles `ValueError` (not a number) and `ZeroDivisionError` (denominator is 0).
- Prints the result when there is no error, and always prints "Operation Complete".

### Task 2: Total of a Price List
- Adds up a list that contains a text value and a negative value.
- Skips both and prints a message for each. A negative price raises a `ValueError`.
- The total for the sample list is 1770.

### Task 3: Age Validation
- `check_age(age)` raises a `ValueError` if the age is not between 1 and 120.
- The error message is caught and printed.

### Task 4: Safe File Reading
- Asks for a filename and prints its first 3 lines. Enter `ss.txt` to test it.
- Handles `FileNotFoundError` and `PermissionError`, and always prints "File operation attempted."

### Task 5: Billing Loop
- Keeps asking for prices until `q` is entered.
- Rejects text and negative values with a message.
- Prints the list of accepted prices and the total bill.
