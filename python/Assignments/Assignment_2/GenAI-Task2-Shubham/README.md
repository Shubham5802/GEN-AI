# Assignment 2: Python - Control Flow (Conditionals & Loops)

**Name:** Shubham
**Project:** Order processing utilities for a small e-commerce store

## Files

| File | Description |
|------|-------------|
| `conditionalAssignment.ipynb` | Jupyter notebook with the solution. Each task is in its own labelled code cell. |
| `README.md` | This file. |

## How to run

1. Open `conditionalAssignment.ipynb` in VS Code or Jupyter.
2. Select a Python 3 kernel.
3. Run each task cell on its own. The tasks do not depend on each other.
4. Task 1 and Task 3 ask for keyboard input.

Only standard Python is used: `if/elif/else`, `for` and `while` loops, `break` and `continue`. No functions, classes, file operations or external libraries.

## Discount rules (used in Tasks 1, 2 and 3)

| Order amount | Discount |
|--------------|----------|
| 2000 or more | 15% |
| 1500 to 1999 | 10% |
| 1000 to 1499 | 7% |
| below 1000 | 0% |

## What each task does

### Task 1: Discount Rules (if / elif / else)
- Reads `order_amount` with `input()`.
- If the input is not a whole number, prints an error message and does nothing else.
- Otherwise applies the discount rules and prints the order amount, discount, subtotal, tax and final total.
- Extra: a fixed 5% tax is added on the amount after discount.

### Task 2: Process Multiple Orders (for loop)
- Goes through `orders = [1200, 2500, 800, 1750, 3000]` with a `for` loop.
- Prints a line for each order in the form `order_amount -> discount% -> final_amount`.
- Prints the total revenue after discounts.
- Extra: prints the number of orders that received a discount.

### Task 3: User Menu (while loop + break/continue)
- A `while` loop keeps showing a menu until the user enters `q`.
  - `1`: add an order amount to a running list
  - `2`: show all orders and the total after discounts
  - `q`: quit (uses `break`)
- Any other choice prints "invalid selection", and `continue` shows the menu again.

### Task 5: Loop Control with Conditions (break & continue)
- Goes through `daily = [200, 150, 0, 400, 50, -1, 300]` with a `for` loop.
  - `-1` is treated as corrupted data, so the loop stops with `break`.
  - `0` means no sales that day, so it is skipped with `continue`.
  - Any other value is added to `total_sales`, and the running total is printed.
- Prints the final total. For this data the result is 800, because the loop stops at `-1`.

## Notes
- The assignment sheet has no Task 4 (it goes from Task 3 to Task 5), so the notebook follows the same numbering.
- Task 1 accepts whole numbers only. Decimals and negative numbers are treated as invalid input.
- In Task 3, option `1` expects a whole number as the order amount.
