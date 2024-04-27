"""
Python Generators - Lazy Evaluation
"""

# Generator function
def count_up_to(n: int):
    """Generate numbers from 1 to n."""
    i = 1
    while i <= n:
        yield i
        i += 1

for num in count_up_to(5):
    print(num)

# Generator expression
squares = (x**2 for x in range(1000000))  # Memory efficient
print(next(squares))  # 0
print(next(squares))  # 1

# Fibonacci generator
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
for _ in range(10):
    print(next(fib), end=" ")

# Generator for reading large files
def read_large_file(file_path: str):
    with open(file_path, "r") as f:
        for line in f:
            yield line.strip()

# send() method
def counter():
    i = 0
    while True:
        received = yield i
        if received is not None:
            i = received
        else:
            i += 1

# yield from (delegation)
def chain(*iterables):
    for iterable in iterables:
        yield from iterable

combined = chain([1, 2], [3, 4], [5, 6])
print(list(combined))  # [1, 2, 3, 4, 5, 6]

# Updated: 2024-04-27
