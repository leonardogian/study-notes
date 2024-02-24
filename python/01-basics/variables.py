"""
Variables and Data Types in Python
Study notes - Learning the fundamentals
"""

# Basic variable assignment
name = "Leonardo"
age = 25
height = 1.75
is_developer = True

# Type checking
print(type(name))    # <class 'str'>
print(type(age))     # <class 'int'>
print(type(height))  # <class 'float'>
print(type(is_developer))  # <class 'bool'>

# Multiple assignment
x, y, z = 1, 2, 3

# Constants (convention)
MAX_CONNECTIONS = 100
API_BASE_URL = "https://api.example.com"

# Type conversion
num_str = "42"
num_int = int(num_str)
num_float = float(num_str)

# f-strings (Python 3.6+)
message = f"Hello, {name}! You are {age} years old."
print(message)

# Updated: 2024-02-24
