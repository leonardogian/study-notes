"""
Python Dictionaries - Key-Value Data Structure
"""

# Creating dictionaries
person = {
    "name": "Leonardo",
    "age": 25,
    "city": "Brazil"
}

# Accessing values
print(person["name"])           # Leonardo
print(person.get("email", "N/A"))  # N/A (default)

# Adding/Updating
person["email"] = "leo@example.com"
person.update({"age": 26, "job": "Developer"})

# Removing
del person["city"]
removed = person.pop("email")

# Dictionary methods
print(person.keys())    # dict_keys
print(person.values())  # dict_values
print(person.items())   # dict_items

# Iteration
for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Nested dictionaries
users = {
    "user1": {"name": "Alice", "age": 25},
    "user2": {"name": "Bob", "age": 30}
}

# Safe access with get
name = users.get("user3", {}).get("name", "Unknown")

# defaultdict for automatic defaults
from collections import defaultdict
word_count = defaultdict(int)
for word in ["a", "b", "a", "c", "a"]:
    word_count[word] += 1

# Updated: 2024-04-14
