"""
Python Functions - Definition, Arguments, Returns
"""

# Basic function
def greet(name):
    """Greet someone by name."""
    return f"Hello, {name}!"

# Default arguments
def power(base, exponent=2):
    return base ** exponent

print(power(3))     # 9
print(power(3, 3))  # 27

# Keyword arguments
def create_user(name, age, city="Unknown"):
    return {"name": name, "age": age, "city": city}

user = create_user(age=25, name="Leo")

# *args and **kwargs
def sum_all(*args):
    return sum(args)

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print(sum_all(1, 2, 3, 4, 5))  # 15
print_info(name="Leo", age=25)

# Type hints (Python 3.5+)
def add_numbers(a: int, b: int) -> int:
    return a + b

# Multiple return values
def get_stats(numbers: list) -> tuple:
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

minimum, maximum, average = get_stats([1, 2, 3, 4, 5])

# Updated: 2024-04-01
