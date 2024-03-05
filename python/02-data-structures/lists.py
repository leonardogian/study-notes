"""
Python Lists - Creation, Methods, Comprehensions
"""

# Creating lists
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4], [5, 6]]

# List methods
fruits = ["apple", "banana"]
fruits.append("cherry")      # Add to end
fruits.insert(0, "mango")    # Insert at index
fruits.extend(["grape", "kiwi"])  # Add multiple

# Removing elements
fruits.remove("banana")      # Remove by value
popped = fruits.pop()        # Remove and return last
del fruits[0]                # Remove by index

# List operations
nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.sort()                  # Sort in place
nums.reverse()               # Reverse in place
print(len(nums))             # Length
print(sum(nums))             # Sum
print(min(nums), max(nums))  # Min, Max

# List comprehensions
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
matrix = [[i*j for j in range(3)] for i in range(3)]

# Filtering with comprehension
words = ["hello", "world", "python", "code"]
long_words = [w for w in words if len(w) > 4]

# Enumerate
for index, value in enumerate(fruits):
    print(f"{index}: {value}")

# Zip
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age}")

# Updated: 2024-03-05
