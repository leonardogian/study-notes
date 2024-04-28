"""
Python Sets - Unique Collections
"""

# Creating sets
fruits = {"apple", "banana", "cherry"}
numbers = set([1, 2, 3, 2, 1])  # {1, 2, 3}

# Adding/Removing
fruits.add("mango")
fruits.remove("banana")  # Raises error if not found
fruits.discard("kiwi")   # No error if not found

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # Union: {1, 2, 3, 4, 5, 6}
print(a & b)  # Intersection: {3, 4}
print(a - b)  # Difference: {1, 2}
print(a ^ b)  # Symmetric diff: {1, 2, 5, 6}

# Membership testing (O(1) average)
if "apple" in fruits:
    print("Found!")

# Frozen sets (immutable)
immutable = frozenset([1, 2, 3])

# Use case: Remove duplicates
names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
unique_names = list(set(names))

# Updated: 2024-04-28
