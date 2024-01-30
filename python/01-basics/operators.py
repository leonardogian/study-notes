"""
Python Operators - Arithmetic, Comparison, Logical
"""

# Arithmetic operators
a, b = 10, 3

print(f"Addition: {a + b}")        # 13
print(f"Subtraction: {a - b}")     # 7
print(f"Multiplication: {a * b}")  # 30
print(f"Division: {a / b}")        # 3.333...
print(f"Floor Division: {a // b}") # 3
print(f"Modulus: {a % b}")         # 1
print(f"Exponent: {a ** b}")       # 1000

# Comparison operators
x, y = 5, 10
print(f"x == y: {x == y}")  # False
print(f"x != y: {x != y}")  # True
print(f"x < y: {x < y}")    # True
print(f"x >= y: {x >= y}")  # False

# Logical operators
is_adult = True
has_license = False

print(f"AND: {is_adult and has_license}")  # False
print(f"OR: {is_adult or has_license}")    # True
print(f"NOT: {not is_adult}")              # False

# Walrus operator (Python 3.8+)
if (n := len("hello")) > 3:
    print(f"String has {n} characters")

# Updated: 2024-01-30
