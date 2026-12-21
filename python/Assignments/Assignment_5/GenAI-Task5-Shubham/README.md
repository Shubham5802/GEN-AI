# Assignment 5: Python Modules and Packages

**Name:** Shubham

## Folder structure

```
GenAI-Task5-Shubham/
├── README.md
└── modules_assignment/
    ├── main.py              # imports and tests everything
    ├── math_utils.py        # module
    ├── string_utils.py      # module
    └── shop_package/        # package
        ├── __init__.py
        ├── billing.py
        └── discount.py
```

## How to run

```
cd modules_assignment
python main.py
```

Only Python 3 is needed. No external libraries are used.

## Modules

| Module | Functions |
|--------|-----------|
| `math_utils` | `add(a, b)`, `subtract(a, b)`, `square(n)` |
| `string_utils` | `capitalize_words(text)`, `reverse_string(text)`, `word_count(text)` |

## Package: `shop_package`

| Module | Function | What it does |
|--------|----------|--------------|
| `discount` | `apply_discount(price, percent)` | Returns a message with the price after a percentage discount. |
| `discount` | `flat_discount(price)` | Returns a message with the price after 50 is taken off. |
| `billing` | `calculate_total(prices)` | Returns the sum of a list of prices. |
| `billing` | `apply_tax(amount)` | Returns the amount with 5% tax added. |

`__init__.py` imports all four functions, so they can also be called directly from `shop_package`.

## What `main.py` shows

- **Task 1:** `import math_utils`, and `from math_utils import square` to call `square` without the module name.
- **Task 2:** using the `string_utils` module.
- **Task 3:** using the package, both through its modules and directly through `__init__.py`.
- **Task 4:** an alias (`import shop_package.discount as disc`) and a specific import (`from shop_package.billing import calculate_total`).
