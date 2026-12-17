# Assignment 1: Python - Data Structures

**Name:** Shubham
**Project:** Inventory Utility for a small e-commerce store

## Files

| File | Description |
|------|-------------|
| `Inventory_Utility.ipynb` | Jupyter notebook with the solution. Each task is in its own clearly labelled code cell. |
| `README.md` | This file. |

## How to run

1. Open `Inventory_Utility.ipynb` in VS Code or Jupyter.
2. Select a Python 3 kernel.
3. Run the cells from top to bottom. The cells share variables, so they must be run in order.
4. In Task 2, the program asks you to type a category to check (for example `fruits`).

Only standard Python is used. No external libraries are needed.

## What each task does

### Task 1: Product Collections (Lists & Tuples)
- `products`: a list of 6 product names.
- `sample_product`: a tuple of `(name, price, category)`.
- Prints the 2nd and last product, appends two new products and prints the updated list.
- Extra: converts the tuple to a list, changes the price, and converts it back to a tuple.

### Task 2: Categories (Sets)
- `categories`: a list of categories matching the products.
- `categories_set`: the set made from that list, which removes the duplicates.
- Adds a new category and shows that adding it again has no effect.
- Checks whether a category exists in the set and prints `True` or `False`.
- Extra: prints the number of unique categories with `len()`.

### Task 3: Product Pricing (Dictionaries)
- `price_dict`: product names mapped to prices.
- Adds a new product, updates the price of an existing product, and removes a product (checking first that it exists).
- Prints the average price using a loop and basic arithmetic.
- Extra: prints the maximum and minimum prices.

### Task 4: Combined Operations
- `catalog`: a list of `(product_name, price, category)` tuples built from the products list and `price_dict`.
- `category_to_products`: a dictionary mapping each category to a list of its products.
- Finds the category with the most products and prints its products.

## Notes
- Products without an entry in `price_dict` (for example one that was removed) appear in `catalog` with a price of `None`.
- Categories are matched to products by position in the list.
