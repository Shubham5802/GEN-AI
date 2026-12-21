# Assignment 3: Python Functions (User-Defined, Recursive, Lambda, Map, Filter)

**Name:** Shubham
**Project:** Small reusable functions for an online billing and utility automation team

## Files

| File | Description |
|------|-------------|
| `Functions.ipynb` | Jupyter notebook with the solution. Each task is in its own labelled code cell. |
| `README.md` | This file. |

## How to run

1. Open `Functions.ipynb` in VS Code or Jupyter.
2. Select a Python 3 kernel.
3. Run each task cell on its own. The tasks do not depend on each other, except that Task 7 needs keyboard input.

Only standard Python is used. No classes, packages, exceptions or file handling.

## What each task does

### Task 1: Price After Discount
- `apply_discount(price, discount_percent=5)` returns the price after discount.
- If the discount is above 60%, no discount is applied.
- Tests: `apply_discount(1000, 10)` gives 900.0 and `apply_discount(500)` gives 475.0.

### Task 2: Recursive Factorial
- A recursive function (named `fibonacci` in the notebook) that calculates the factorial of a number.
- Test: an input of 5 gives 120.

### Task 3: GST Calculator (lambda)
- `gst` adds 18% GST to a price: `gst(100)` gives 118.0.
- Extra: `gst_discount` takes a price and a discount percent. It subtracts the discount and adds 18% GST calculated on the original price.

### Task 4: map()
- Applies 18% GST to every price in a list using `map()` with a lambda.
- Prints the original prices and the prices after GST.

### Task 5: filter()
- Splits a list of prices into those greater than 500 and those less than or equal to 500.
- Prints both lists.

### Task 6: Combined Utility Function
- `process_prices()` applies a 10% discount with `map()`, then keeps discounted prices above 300 with `filter()`.
- Returns both lists.

### Task 7: Menu Using Functions
- `add_price`, `get_average_price` and `get_max_price` work on a list of prices.
- A `while` loop shows the menu:
  - `1`: add a price
  - `2`: show the average price
  - `3`: show the highest price
  - `q`: quit
- Add at least one price before choosing option `2`.
