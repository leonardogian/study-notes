"""
String Methods and Formatting
"""

text = "  Hello, World!  "

# Basic methods
print(text.strip())       # Remove whitespace
print(text.lower())       # lowercase
print(text.upper())       # UPPERCASE
print(text.replace("World", "Python"))

# Slicing
s = "Python"
print(s[0])      # P
print(s[-1])     # n
print(s[0:3])    # Pyt
print(s[::-1])   # nohtyP (reverse)

# String methods
words = "apple,banana,cherry"
fruits = words.split(",")  # ['apple', 'banana', 'cherry']
joined = "-".join(fruits)  # 'apple-banana-cherry'

# Check methods
email = "test@example.com"
print(email.startswith("test"))  # True
print(email.endswith(".com"))    # True
print("example" in email)        # True

# Formatting
name = "Leonardo"
age = 25

# f-string (recommended)
print(f"{name} is {age} years old")

# format method
print("{} is {} years old".format(name, age))

# Named placeholders
print("{n} is {a} years old".format(n=name, a=age))

# Updated: 2024-02-01
