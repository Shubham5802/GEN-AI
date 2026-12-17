# Task 1 imports
import math_utils
from math_utils import square

# Task 2 imports
import string_utils

# task 3 imports
import shop_package

# Task 4 imports
import shop_package.discount as disc
from shop_package.billing import calculate_total

# Task 1 code
print(math_utils.add(3,4))
print(math_utils.subtract(3,12))
print(math_utils.square(5))

print(f"square: {square(7)}\nthis line will give square without mentioning package name")
# if we try the same for add or substract then it will not work

# Task 2 code
print(string_utils.capitalize_words('shubham saxena'))
print(string_utils.reverse_string('shubham'))
print(string_utils.word_count('my name is shubham saxena'))

# Task 3 Code

print(f"\nTASK 3 code below:\n{shop_package.discount.apply_discount(100,5)}")
print(shop_package.flat_discount(100))

prices=[1000,300,500]
print(shop_package.calculate_total(prices))
print(shop_package.billing.apply_tax(500))

# IMPORTANT : packages defined in __init__.py are accessible without writing complete package path

# Task 4 code
print(f"\nTask 4  : \n{disc.apply_discount(1000,10)}")
print(calculate_total([100,200,300]))