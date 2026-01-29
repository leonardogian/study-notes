#!/usr/bin/env python3
"""
Script para gerar study-notes com commits históricos.
Cria 200+ commits distribuídos em 2 anos (Jan 2024 - Jan 2026).

Uso:
    python generate_study_notes.py
"""

import os
import subprocess
import random
from datetime import datetime, timedelta
from pathlib import Path

# Configuração
REPO_PATH = Path(__file__).parent
START_DATE = datetime(2024, 1, 8)  # Segunda-feira
END_DATE = datetime(2026, 1, 28)

# ============================================================================
# CONTEÚDO DAS NOTAS DE ESTUDO
# ============================================================================

STUDY_CONTENT = {
    # FASE 1: Python Basics (Jan-Abr 2024)
    "python/01-basics/variables.py": '''"""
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
''',

    "python/01-basics/operators.py": '''"""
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
''',

    "python/01-basics/strings.py": '''"""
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
''',

    "python/02-data-structures/lists.py": '''"""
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
''',

    "python/02-data-structures/dictionaries.py": '''"""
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
''',

    "python/02-data-structures/sets.py": '''"""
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
''',

    "python/03-functions/basics.py": '''"""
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
''',

    "python/03-functions/decorators.py": '''"""
Python Decorators - Function Wrappers
"""

import functools
import time

# Basic decorator
def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")

# Timer decorator
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

# Decorator with arguments
def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

# Class-based decorator
class CountCalls:
    def __init__(self, func):
        self.func = func
        self.count = 0
    
    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"Call {self.count}")
        return self.func(*args, **kwargs)

@CountCalls
def my_function():
    print("Function executed")
''',

    "python/04-oop/classes.py": '''"""
Python OOP - Classes and Objects
"""

class Person:
    """A simple Person class."""
    
    # Class attribute
    species = "Homo sapiens"
    
    def __init__(self, name: str, age: int):
        # Instance attributes
        self.name = name
        self.age = age
        self._private = "private value"  # Convention for private
    
    def greet(self) -> str:
        return f"Hello, I'm {self.name}"
    
    def birthday(self) -> None:
        self.age += 1
        print(f"Happy birthday! Now {self.age} years old.")
    
    @property
    def is_adult(self) -> bool:
        return self.age >= 18
    
    @classmethod
    def from_birth_year(cls, name: str, birth_year: int):
        age = 2024 - birth_year
        return cls(name, age)
    
    @staticmethod
    def is_valid_age(age: int) -> bool:
        return 0 <= age <= 150
    
    def __str__(self) -> str:
        return f"Person(name={self.name}, age={self.age})"
    
    def __repr__(self) -> str:
        return f"Person({self.name!r}, {self.age})"


# Usage
person = Person("Leonardo", 25)
print(person.greet())
print(person.is_adult)

# Class method usage
person2 = Person.from_birth_year("Alice", 1995)
''',

    "python/04-oop/inheritance.py": '''"""
Python OOP - Inheritance and Polymorphism
"""

from abc import ABC, abstractmethod

# Abstract base class
class Animal(ABC):
    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def speak(self) -> str:
        pass
    
    def describe(self) -> str:
        return f"I am {self.name}"

# Concrete classes
class Dog(Animal):
    def speak(self) -> str:
        return f"{self.name} says Woof!"
    
    def fetch(self) -> str:
        return f"{self.name} is fetching the ball"

class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name} says Meow!"
    
    def scratch(self) -> str:
        return f"{self.name} is scratching"

# Multiple inheritance
class Flyable:
    def fly(self) -> str:
        return f"{self.name} is flying"

class Bird(Animal, Flyable):
    def speak(self) -> str:
        return f"{self.name} says Tweet!"

# Polymorphism
def animal_sounds(animals: list[Animal]) -> None:
    for animal in animals:
        print(animal.speak())

animals = [Dog("Rex"), Cat("Whiskers"), Bird("Tweety")]
animal_sounds(animals)

# Super() for parent access
class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name: str, salary: float, department: str):
        super().__init__(name, salary)
        self.department = department
''',

    "python/05-file-handling/files.py": '''"""
File Handling in Python
"""

from pathlib import Path
import json
import csv

# Reading files
with open("example.txt", "r") as f:
    content = f.read()          # Read entire file
    # lines = f.readlines()     # Read as list of lines

# Writing files
with open("output.txt", "w") as f:
    f.write("Hello, World!\\n")
    f.writelines(["Line 1\\n", "Line 2\\n"])

# Appending
with open("output.txt", "a") as f:
    f.write("Appended line\\n")

# Using pathlib (modern approach)
path = Path("data/file.txt")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text("Content here")
content = path.read_text()

# JSON handling
data = {"name": "Leonardo", "age": 25}

# Write JSON
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Read JSON
with open("data.json", "r") as f:
    loaded = json.load(f)

# CSV handling
rows = [
    ["name", "age", "city"],
    ["Alice", 25, "NYC"],
    ["Bob", 30, "LA"]
]

# Write CSV
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# Read CSV
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["age"])
''',

    "python/06-advanced/generators.py": '''"""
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
''',

    "python/06-advanced/context_managers.py": '''"""
Python Context Managers - Resource Management
"""

from contextlib import contextmanager
import time

# Using context manager
with open("file.txt", "w") as f:
    f.write("Hello")
# File automatically closed

# Class-based context manager
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.end = time.perf_counter()
        self.elapsed = self.end - self.start
        print(f"Elapsed: {self.elapsed:.4f} seconds")
        return False  # Don't suppress exceptions

with Timer() as t:
    time.sleep(0.5)

# Function-based with decorator
@contextmanager
def managed_resource(name):
    print(f"Acquiring {name}")
    try:
        yield name
    finally:
        print(f"Releasing {name}")

with managed_resource("database") as db:
    print(f"Using {db}")

# Database connection example
@contextmanager
def database_connection(host: str):
    conn = {"host": host, "connected": True}  # Simulated
    print(f"Connected to {host}")
    try:
        yield conn
    finally:
        conn["connected"] = False
        print(f"Disconnected from {host}")

with database_connection("localhost") as conn:
    print(f"Running queries on {conn['host']}")
''',

    # FASE 2: SQL (Mai-Ago 2024)
    "sql/01-basics/select.sql": '''-- SQL Basics: SELECT statements
-- Learning fundamental queries

-- Basic SELECT
SELECT * FROM users;

SELECT name, email FROM users;

-- WHERE clause
SELECT * FROM users WHERE age > 18;

SELECT * FROM products 
WHERE price BETWEEN 10 AND 100;

-- Pattern matching
SELECT * FROM users 
WHERE email LIKE '%@gmail.com';

SELECT * FROM products 
WHERE name LIKE 'Phone%';

-- NULL handling
SELECT * FROM users WHERE phone IS NULL;
SELECT * FROM users WHERE phone IS NOT NULL;

-- IN operator
SELECT * FROM users 
WHERE country IN ('Brazil', 'Argentina', 'Chile');

-- ORDER BY
SELECT * FROM products 
ORDER BY price DESC;

SELECT * FROM users 
ORDER BY created_at DESC, name ASC;

-- LIMIT and OFFSET
SELECT * FROM products 
ORDER BY price DESC 
LIMIT 10 OFFSET 20;

-- DISTINCT
SELECT DISTINCT category FROM products;

-- Aliases
SELECT 
    first_name AS name,
    email AS contact
FROM users;
''',

    "sql/02-joins/inner_join.sql": '''-- SQL JOINs - Combining Tables
-- Understanding different join types

-- Sample schema:
-- users (id, name, email)
-- orders (id, user_id, product_id, quantity, created_at)
-- products (id, name, price, category)

-- INNER JOIN: Only matching rows
SELECT 
    u.name,
    o.id AS order_id,
    p.name AS product_name,
    o.quantity
FROM users u
INNER JOIN orders o ON u.id = o.user_id
INNER JOIN products p ON o.product_id = p.id;

-- LEFT JOIN: All from left, matching from right
SELECT 
    u.name,
    COUNT(o.id) AS order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name;

-- RIGHT JOIN: All from right, matching from left
SELECT 
    p.name AS product,
    COUNT(o.id) AS times_ordered
FROM orders o
RIGHT JOIN products p ON o.product_id = p.id
GROUP BY p.id, p.name;

-- FULL OUTER JOIN: All rows from both tables
SELECT 
    u.name,
    o.id AS order_id
FROM users u
FULL OUTER JOIN orders o ON u.id = o.user_id;

-- Self JOIN
SELECT 
    e.name AS employee,
    m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id;
''',

    "sql/03-aggregations/group_by.sql": '''-- SQL Aggregations - GROUP BY and Aggregate Functions

-- Basic aggregates
SELECT 
    COUNT(*) AS total_users,
    AVG(age) AS avg_age,
    MIN(age) AS youngest,
    MAX(age) AS oldest,
    SUM(balance) AS total_balance
FROM users;

-- GROUP BY basic
SELECT 
    country,
    COUNT(*) AS user_count
FROM users
GROUP BY country
ORDER BY user_count DESC;

-- Multiple columns
SELECT 
    country,
    city,
    COUNT(*) AS users
FROM users
GROUP BY country, city;

-- HAVING (filter after aggregation)
SELECT 
    category,
    AVG(price) AS avg_price,
    COUNT(*) AS product_count
FROM products
GROUP BY category
HAVING AVG(price) > 50
ORDER BY avg_price DESC;

-- Combining with JOINs
SELECT 
    u.name,
    COUNT(o.id) AS order_count,
    SUM(o.quantity * p.price) AS total_spent
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
LEFT JOIN products p ON o.product_id = p.id
GROUP BY u.id, u.name
HAVING COUNT(o.id) > 0
ORDER BY total_spent DESC;

-- Date-based aggregation
SELECT 
    DATE_TRUNC('month', created_at) AS month,
    COUNT(*) AS orders,
    SUM(total) AS revenue
FROM orders
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY month;
''',

    "sql/04-window-functions/ranking.sql": '''-- SQL Window Functions - Advanced Analytics

-- ROW_NUMBER: Unique sequential number
SELECT 
    name,
    category,
    price,
    ROW_NUMBER() OVER (
        PARTITION BY category 
        ORDER BY price DESC
    ) AS price_rank
FROM products;

-- RANK and DENSE_RANK
SELECT 
    name,
    score,
    RANK() OVER (ORDER BY score DESC) AS rank,
    DENSE_RANK() OVER (ORDER BY score DESC) AS dense_rank
FROM students;

-- LEAD and LAG: Access previous/next rows
SELECT 
    date,
    revenue,
    LAG(revenue, 1) OVER (ORDER BY date) AS prev_revenue,
    revenue - LAG(revenue, 1) OVER (ORDER BY date) AS growth
FROM daily_sales;

-- Running totals
SELECT 
    date,
    amount,
    SUM(amount) OVER (
        ORDER BY date 
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total
FROM transactions;

-- Moving average
SELECT 
    date,
    value,
    AVG(value) OVER (
        ORDER BY date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS moving_avg_7d
FROM metrics;

-- Percentiles
SELECT 
    name,
    salary,
    PERCENT_RANK() OVER (ORDER BY salary) AS percentile,
    NTILE(4) OVER (ORDER BY salary) AS quartile
FROM employees;

-- First/Last value in partition
SELECT 
    category,
    name,
    price,
    FIRST_VALUE(name) OVER (
        PARTITION BY category 
        ORDER BY price DESC
    ) AS most_expensive
FROM products;
''',

    "sql/05-optimization/indexes.sql": '''-- SQL Optimization - Indexes and Query Performance

-- Creating indexes
CREATE INDEX idx_users_email ON users(email);

CREATE INDEX idx_orders_user_date 
ON orders(user_id, created_at);

-- Unique index
CREATE UNIQUE INDEX idx_users_email_unique 
ON users(email);

-- Partial index
CREATE INDEX idx_active_users 
ON users(email) 
WHERE is_active = true;

-- Expression index
CREATE INDEX idx_users_lower_email 
ON users(LOWER(email));

-- Explain query plan
EXPLAIN ANALYZE
SELECT * FROM users WHERE email = 'test@example.com';

-- Common optimization patterns

-- Use covering indexes
CREATE INDEX idx_products_category_price 
ON products(category, price) 
INCLUDE (name);

-- Avoid SELECT *
-- Bad
SELECT * FROM large_table WHERE id = 1;
-- Good
SELECT id, name, email FROM large_table WHERE id = 1;

-- Use EXISTS instead of IN for large subqueries
-- Instead of:
SELECT * FROM users 
WHERE id IN (SELECT user_id FROM orders);

-- Use:
SELECT * FROM users u
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.user_id = u.id
);

-- Batch operations for large updates
UPDATE users SET status = 'archived'
WHERE created_at < '2020-01-01'
LIMIT 1000;
''',

    # FASE 3: Frameworks (Set-Dez 2024)
    "frameworks/fastapi/hello_api.py": '''"""
FastAPI - Getting Started
Building modern Python APIs
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI(
    title="Study Notes API",
    description="Learning FastAPI",
    version="1.0.0"
)

# Pydantic models for validation
class Item(BaseModel):
    name: str
    price: float
    is_available: bool = True
    description: Optional[str] = None

class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    message: str

# In-memory storage
items_db: dict[int, Item] = {}
item_counter = 0

# Routes
@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI!"}

@app.get("/items")
async def list_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    items = list(items_db.items())[skip:skip+limit]
    return {"items": [{"id": k, **v.dict()} for k, v in items]}

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **items_db[item_id].dict()}

@app.post("/items", response_model=ItemResponse)
async def create_item(item: Item):
    global item_counter
    item_counter += 1
    items_db[item_counter] = item
    return ItemResponse(
        id=item_counter,
        name=item.name,
        price=item.price,
        message="Item created successfully"
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
''',

    "frameworks/fastapi/crud.py": '''"""
FastAPI CRUD Operations with SQLAlchemy
"""

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from typing import List

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./study.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# SQLAlchemy Model
class ProductDB(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Float)

Base.metadata.create_all(bind=engine)

# Pydantic Schemas
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float

class Product(ProductCreate):
    id: int
    
    class Config:
        from_attributes = True

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# FastAPI app
app = FastAPI()

@app.post("/products/", response_model=Product)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = ProductDB(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.get("/products/", response_model=List[Product])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(ProductDB).offset(skip).limit(limit).all()

@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(product)
    db.commit()
    return {"message": "Product deleted"}
''',

    "frameworks/docker/Dockerfile": '''# Dockerfile for Python FastAPI Application
# Study notes on containerization

# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1 \\
    PIP_NO_CACHE_DIR=1

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (caching optimization)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --upgrade pip && \\
    pip install -r requirements.txt

# Copy application code
COPY . .

# Create non-root user for security
RUN adduser --disabled-password --gecos '' appuser && \\
    chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:8000/health || exit 1

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
''',

    "frameworks/docker/compose.yaml": '''# Docker Compose for multi-container development
# Study notes on orchestration

services:
  # Main application
  api:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/app
      - REDIS_URL=redis://cache:6379
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_started
    volumes:
      - ./src:/app/src:ro  # Read-only for development
    restart: unless-stopped

  # PostgreSQL Database
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: app
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d app"]
      interval: 5s
      timeout: 5s
      retries: 5

  # Redis Cache
  cache:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data

  # Database Admin UI (development only)
  adminer:
    image: adminer
    ports:
      - "8080:8080"
    depends_on:
      - db

volumes:
  postgres_data:
  redis_data:

networks:
  default:
    name: study-network
''',

    "frameworks/pandas/dataframes.py": '''"""
Pandas DataFrames - Data Manipulation
Study notes on data analysis
"""

import pandas as pd
import numpy as np

# Creating DataFrames
data = {
    "name": ["Alice", "Bob", "Charlie", "Diana"],
    "age": [25, 30, 35, 28],
    "city": ["NYC", "LA", "NYC", "Chicago"],
    "salary": [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)

# From CSV
# df = pd.read_csv("data.csv")

# Basic exploration
print(df.head())           # First 5 rows
print(df.tail(2))          # Last 2 rows
print(df.shape)            # (rows, cols)
print(df.dtypes)           # Data types
print(df.describe())       # Statistics
print(df.info())           # Summary

# Selection
print(df["name"])          # Single column
print(df[["name", "age"]]) # Multiple columns
print(df.iloc[0])          # Row by index
print(df.loc[0, "name"])   # Specific cell

# Filtering
adults = df[df["age"] >= 30]
nyc_people = df[df["city"] == "NYC"]
high_earners = df[(df["salary"] > 55000) & (df["age"] < 35)]

# Adding columns
df["bonus"] = df["salary"] * 0.1
df["full_info"] = df["name"] + " - " + df["city"]

# Aggregations
print(df["salary"].mean())
print(df["salary"].sum())
print(df.groupby("city")["salary"].mean())

# Groupby
city_stats = df.groupby("city").agg({
    "salary": ["mean", "max", "count"],
    "age": "mean"
}).round(2)

# Sorting
df_sorted = df.sort_values("salary", ascending=False)
df_multi_sort = df.sort_values(["city", "salary"])

# Missing values
df["phone"] = [None, "123", None, "456"]
print(df.isna().sum())     # Count nulls
df_clean = df.dropna()     # Remove nulls
df_filled = df.fillna("Unknown")  # Fill nulls

# Apply functions
df["name_upper"] = df["name"].apply(str.upper)
df["salary_grade"] = df["salary"].apply(
    lambda x: "High" if x > 55000 else "Normal"
)
''',

    # FASE 4: AI/LLMs (Jan 2025 - Jan 2026)
    "ai-ml/langchain/basics.py": '''"""
LangChain Basics - Building LLM Applications
Study notes on AI development
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7
)

# Simple chain
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}")
])

chain = prompt | llm | StrOutputParser()

# Invoke
response = chain.invoke({"input": "What is Python?"})
print(response)

# With memory (conversation)
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

memory = ConversationBufferMemory()
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# Multiple turns
conversation.predict(input="Hi, I'm learning LangChain")
conversation.predict(input="What are the main concepts?")
conversation.predict(input="Tell me more about chains")

# Structured output
from pydantic import BaseModel, Field

class Topic(BaseModel):
    name: str = Field(description="Topic name")
    difficulty: str = Field(description="beginner/intermediate/advanced")
    summary: str = Field(description="Brief summary")

structured_llm = llm.with_structured_output(Topic)
result = structured_llm.invoke("Tell me about Python decorators")
print(f"Topic: {result.name}, Level: {result.difficulty}")
''',

    "ai-ml/langgraph/agents.py": '''"""
LangGraph - Multi-Agent Orchestration
Study notes on agentic AI systems
"""

from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
from operator import add

# Define state
class AgentState(TypedDict):
    messages: Annotated[list, add]
    next_agent: str
    task_complete: bool

# Define agents as nodes
def research_agent(state: AgentState) -> dict:
    """Research agent gathers information."""
    messages = state["messages"]
    # Simulate research
    result = f"Research complete: Found 5 relevant sources"
    return {
        "messages": [result],
        "next_agent": "analyzer"
    }

def analyzer_agent(state: AgentState) -> dict:
    """Analyzer agent processes information."""
    messages = state["messages"]
    result = f"Analysis complete: Key insights identified"
    return {
        "messages": [result],
        "next_agent": "writer"
    }

def writer_agent(state: AgentState) -> dict:
    """Writer agent creates final output."""
    messages = state["messages"]
    result = f"Report generated based on {len(messages)} inputs"
    return {
        "messages": [result],
        "task_complete": True
    }

# Router function
def route_next(state: AgentState) -> str:
    if state.get("task_complete"):
        return END
    return state.get("next_agent", "research")

# Build graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("research", research_agent)
workflow.add_node("analyzer", analyzer_agent)
workflow.add_node("writer", writer_agent)

# Add edges
workflow.set_entry_point("research")
workflow.add_conditional_edges(
    "research",
    route_next,
    {"analyzer": "analyzer", END: END}
)
workflow.add_conditional_edges(
    "analyzer",
    route_next,
    {"writer": "writer", END: END}
)
workflow.add_conditional_edges(
    "writer",
    route_next,
    {END: END}
)

# Compile
app = workflow.compile()

# Run
result = app.invoke({
    "messages": ["Research AI trends"],
    "next_agent": "research",
    "task_complete": False
})
print(result["messages"])
''',

    "ai-ml/rag/vector_store.py": '''"""
RAG - Retrieval Augmented Generation
Study notes on knowledge-enhanced AI
"""

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Initialize embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Sample documents
documents = [
    "Python is a high-level programming language.",
    "FastAPI is a modern web framework for Python.",
    "LangChain helps build LLM applications.",
    "RAG combines retrieval with generation.",
    "Vector databases store embeddings for semantic search."
]

# Split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = text_splitter.create_documents(documents)

# Create vector store
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# Create retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# RAG prompt
template = """Answer based on the context below.

Context:
{context}

Question: {question}

Answer:"""

prompt = ChatPromptTemplate.from_template(template)

# Build RAG chain
llm = ChatOpenAI(model="gpt-4", temperature=0)

def format_docs(docs):
    return "\\n\\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# Query
response = rag_chain.invoke("What is FastAPI?")
print(response)

# With sources
from langchain_core.runnables import RunnableParallel

rag_with_sources = RunnableParallel(
    {"context": retriever, "question": RunnablePassthrough()}
).assign(answer=prompt | llm | StrOutputParser())
''',

    "ai-ml/google-agents-sdk/adk_basics.py": '''"""
Google Agents SDK - Building AI Agents
Study notes on Google's agent framework
"""

# Note: This is educational pseudo-code based on public documentation
# Actual implementation may vary

from google.adk import Agent, Tool, Runner
from typing import Optional

# Define tools
class SearchTool(Tool):
    """Tool for web search."""
    
    name = "search"
    description = "Search the web for information"
    
    def run(self, query: str) -> str:
        # Simulated search
        return f"Search results for: {query}"

class CalculatorTool(Tool):
    """Tool for calculations."""
    
    name = "calculator"
    description = "Perform mathematical calculations"
    
    def run(self, expression: str) -> str:
        try:
            result = eval(expression)  # Simplified
            return f"Result: {result}"
        except Exception as e:
            return f"Error: {str(e)}"

# Define agent
class ResearchAgent(Agent):
    """Research assistant agent."""
    
    name = "research_assistant"
    description = "An agent that helps with research tasks"
    
    tools = [SearchTool(), CalculatorTool()]
    
    system_prompt = """You are a helpful research assistant.
    Use the available tools to find information and answer questions.
    Always cite your sources."""
    
    async def process(self, message: str) -> str:
        # Agent logic
        if "search" in message.lower():
            return await self.use_tool("search", message)
        elif any(char in message for char in "+-*/"):
            return await self.use_tool("calculator", message)
        else:
            return await self.generate_response(message)

# Multi-agent system
class OrchestratorAgent(Agent):
    """Orchestrates multiple specialized agents."""
    
    sub_agents = {
        "research": ResearchAgent(),
        # "code": CodeAgent(),
        # "data": DataAgent(),
    }
    
    async def delegate(self, task: str, agent_name: str) -> str:
        agent = self.sub_agents.get(agent_name)
        if agent:
            return await agent.process(task)
        return "Agent not found"

# Usage
async def main():
    agent = ResearchAgent()
    runner = Runner(agent)
    
    response = await runner.run("Search for Python best practices")
    print(response)

# Run
# asyncio.run(main())
''',

    # === MAIS SQL PARA DIVERSIFICAR ===
    "sql/02-joins/complex_joins.sql": '''-- Complex JOIN patterns for data analysis
-- Advanced SQL study notes

-- Multiple table joins with aggregation
SELECT 
    c.name AS customer,
    COUNT(DISTINCT o.id) AS total_orders,
    SUM(oi.quantity * p.price) AS total_spent,
    AVG(p.price) AS avg_product_price
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
LEFT JOIN order_items oi ON o.id = oi.order_id
LEFT JOIN products p ON oi.product_id = p.id
WHERE o.created_at >= DATE_TRUNC('year', CURRENT_DATE)
GROUP BY c.id, c.name
HAVING COUNT(DISTINCT o.id) > 0
ORDER BY total_spent DESC
LIMIT 100;

-- Self-join for hierarchical data
WITH RECURSIVE org_tree AS (
    -- Base case: top-level employees
    SELECT 
        id, 
        name, 
        manager_id, 
        1 AS level,
        name::TEXT AS path
    FROM employees 
    WHERE manager_id IS NULL
    
    UNION ALL
    
    -- Recursive case: subordinates
    SELECT 
        e.id, 
        e.name, 
        e.manager_id, 
        ot.level + 1,
        ot.path || ' > ' || e.name
    FROM employees e
    INNER JOIN org_tree ot ON e.manager_id = ot.id
)
SELECT * FROM org_tree ORDER BY path;

-- Cross join for date dimension
SELECT 
    d.date,
    COALESCE(s.revenue, 0) AS revenue,
    COALESCE(s.orders, 0) AS orders
FROM (
    SELECT generate_series(
        '2024-01-01'::date,
        CURRENT_DATE,
        '1 day'::interval
    )::date AS date
) d
LEFT JOIN daily_sales s ON d.date = s.sale_date
ORDER BY d.date;
''',

    "sql/03-aggregations/advanced_analytics.sql": '''-- Advanced SQL Analytics
-- Business intelligence queries

-- Cohort analysis
WITH cohorts AS (
    SELECT 
        user_id,
        DATE_TRUNC('month', MIN(created_at)) AS cohort_month
    FROM orders
    GROUP BY user_id
),
monthly_activity AS (
    SELECT 
        c.cohort_month,
        DATE_TRUNC('month', o.created_at) AS activity_month,
        COUNT(DISTINCT o.user_id) AS active_users
    FROM orders o
    JOIN cohorts c ON o.user_id = c.user_id
    GROUP BY c.cohort_month, DATE_TRUNC('month', o.created_at)
)
SELECT 
    cohort_month,
    activity_month,
    active_users,
    EXTRACT(MONTH FROM activity_month) - EXTRACT(MONTH FROM cohort_month) AS months_since_cohort
FROM monthly_activity
ORDER BY cohort_month, activity_month;

-- Funnel analysis
SELECT 
    COUNT(*) FILTER (WHERE step >= 1) AS visited_site,
    COUNT(*) FILTER (WHERE step >= 2) AS viewed_product,
    COUNT(*) FILTER (WHERE step >= 3) AS added_to_cart,
    COUNT(*) FILTER (WHERE step >= 4) AS started_checkout,
    COUNT(*) FILTER (WHERE step >= 5) AS completed_purchase,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE step >= 5) / 
        NULLIF(COUNT(*) FILTER (WHERE step >= 1), 0), 
        2
    ) AS conversion_rate
FROM user_funnel_events
WHERE event_date >= CURRENT_DATE - INTERVAL '30 days';

-- Year-over-year comparison
SELECT 
    DATE_TRUNC('month', created_at) AS month,
    SUM(amount) AS current_year,
    LAG(SUM(amount), 12) OVER (ORDER BY DATE_TRUNC('month', created_at)) AS previous_year,
    ROUND(
        100.0 * (SUM(amount) - LAG(SUM(amount), 12) OVER (ORDER BY DATE_TRUNC('month', created_at))) /
        NULLIF(LAG(SUM(amount), 12) OVER (ORDER BY DATE_TRUNC('month', created_at)), 0),
        2
    ) AS yoy_growth_pct
FROM sales
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY month;
''',

    "sql/04-window-functions/advanced_windows.sql": '''-- Advanced Window Functions
-- Data analysis patterns

-- Running totals with reset
SELECT 
    date,
    category,
    amount,
    SUM(amount) OVER (
        PARTITION BY category 
        ORDER BY date 
        ROWS UNBOUNDED PRECEDING
    ) AS running_total,
    SUM(amount) OVER (
        PARTITION BY category, DATE_TRUNC('month', date)
        ORDER BY date
        ROWS UNBOUNDED PRECEDING
    ) AS monthly_running_total
FROM transactions;

-- Gap and Island detection
WITH numbered AS (
    SELECT 
        date,
        value,
        date - (ROW_NUMBER() OVER (ORDER BY date))::int AS grp
    FROM daily_values
    WHERE value > 100  -- threshold
)
SELECT 
    MIN(date) AS streak_start,
    MAX(date) AS streak_end,
    COUNT(*) AS streak_days,
    AVG(value) AS avg_value
FROM numbered
GROUP BY grp
ORDER BY streak_start;

-- Median calculation
SELECT 
    category,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS median_price,
    PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY price) AS q1,
    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY price) AS q3
FROM products
GROUP BY category;

-- Session analysis
WITH sessions AS (
    SELECT 
        user_id,
        event_time,
        CASE 
            WHEN event_time - LAG(event_time) OVER (
                PARTITION BY user_id ORDER BY event_time
            ) > INTERVAL '30 minutes'
            THEN 1
            ELSE 0
        END AS new_session
    FROM user_events
),
session_ids AS (
    SELECT 
        *,
        SUM(new_session) OVER (
            PARTITION BY user_id ORDER BY event_time
        ) AS session_id
    FROM sessions
)
SELECT 
    user_id,
    session_id,
    MIN(event_time) AS session_start,
    MAX(event_time) AS session_end,
    COUNT(*) AS events_in_session
FROM session_ids
GROUP BY user_id, session_id;
''',

    # === YAML/CONFIG FILES ===
    "frameworks/docker/docker-compose.prod.yaml": '''# Production Docker Compose Configuration
# Study notes on production deployment

services:
  api:
    image: ${REGISTRY}/api:${VERSION:-latest}
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 256M
      restart_policy:
        condition: on-failure
        delay: 5s
        max_attempts: 3
    environment:
      - NODE_ENV=production
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      - LOG_LEVEL=info
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
    networks:
      - app-network
    secrets:
      - db_password
      - api_key

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - api
    networks:
      - app-network

  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes --maxmemory 256mb --maxmemory-policy allkeys-lru
    volumes:
      - redis_data:/data
    networks:
      - app-network

networks:
  app-network:
    driver: overlay
    attachable: true

volumes:
  redis_data:

secrets:
  db_password:
    external: true
  api_key:
    external: true
''',

    "frameworks/kubernetes/deployment.yaml": '''# Kubernetes Deployment
# Study notes on K8s orchestration

apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-deployment
  labels:
    app: api
    environment: production
spec:
  replicas: 3
  selector:
    matchLabels:
      app: api
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: api
    spec:
      containers:
      - name: api
        image: myregistry/api:v1.0.0
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: app-secrets
              key: database-url
        - name: LOG_LEVEL
          value: "info"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
        volumeMounts:
        - name: config-volume
          mountPath: /app/config
      volumes:
      - name: config-volume
        configMap:
          name: app-config
---
apiVersion: v1
kind: Service
metadata:
  name: api-service
spec:
  selector:
    app: api
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
''',

    # === MARKDOWN DOCUMENTATION ===
    "docs/git-workflow.md": '''# Git Workflow Guide

Study notes on Git best practices.

## Branch Strategy

```
main ─────────────────────────────────────────►
       \\                    /
        develop ───────────►
            \\      /    \\      /
            feature-1    feature-2
```

## Commit Message Convention

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation |
| `style` | Formatting |
| `refactor` | Code restructuring |
| `test` | Adding tests |
| `chore` | Maintenance |

## Common Commands

```bash
# Create feature branch
git checkout -b feature/my-feature develop

# Interactive rebase
git rebase -i HEAD~3

# Squash commits
git merge --squash feature-branch

# Cherry-pick specific commit
git cherry-pick abc123

# Stash changes
git stash push -m "WIP: feature"
git stash pop
```

## Merge vs Rebase

### When to Merge
- Public/shared branches
- Preserving history

### When to Rebase
- Local feature branches
- Clean linear history

## Git Hooks

```bash
# pre-commit hook example
#!/bin/sh
npm run lint
npm run test
```
''',

    "docs/api-design.md": '''# REST API Design Guide

Study notes on API best practices.

## HTTP Methods

| Method | Usage | Idempotent |
|--------|-------|------------|
| GET | Retrieve | Yes |
| POST | Create | No |
| PUT | Replace | Yes |
| PATCH | Partial update | No |
| DELETE | Remove | Yes |

## Status Codes

### Success (2xx)
- `200 OK` - Request succeeded
- `201 Created` - Resource created
- `204 No Content` - Success, no body

### Client Errors (4xx)
- `400 Bad Request` - Invalid syntax
- `401 Unauthorized` - Auth required
- `403 Forbidden` - No permission
- `404 Not Found` - Resource not found
- `422 Unprocessable` - Validation error

### Server Errors (5xx)
- `500 Internal Error` - Server error
- `503 Service Unavailable` - Temporary

## URL Design

```
# Good
GET    /users
GET    /users/{id}
POST   /users
PUT    /users/{id}
DELETE /users/{id}

# Nested resources
GET    /users/{id}/orders
POST   /users/{id}/orders

# Filtering
GET    /products?category=electronics&price_min=100

# Pagination
GET    /products?page=2&limit=20
```

## Response Format

```json
{
  "data": {
    "id": 1,
    "name": "Product",
    "price": 99.99
  },
  "meta": {
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

## Error Response

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input",
    "details": [
      {"field": "email", "message": "Invalid format"}
    ]
  }
}
```
''',

    "docs/data-modeling.md": '''# Data Modeling Guide

Study notes on database design.

## Normalization Levels

### 1NF - First Normal Form
- Atomic values (no arrays/lists)
- Unique column names
- Single value per cell

### 2NF - Second Normal Form
- 1NF + no partial dependencies
- Non-key columns depend on entire PK

### 3NF - Third Normal Form
- 2NF + no transitive dependencies
- Non-key columns depend only on PK

## Common Patterns

### One-to-Many

```sql
-- Parent table
CREATE TABLE authors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

-- Child table
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author_id INT REFERENCES authors(id)
);
```

### Many-to-Many

```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100)
);

-- Junction table
CREATE TABLE enrollments (
    student_id INT REFERENCES students(id),
    course_id INT REFERENCES courses(id),
    enrolled_at TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (student_id, course_id)
);
```

## Indexing Strategy

```sql
-- B-tree (default): equality, range
CREATE INDEX idx_users_email ON users(email);

-- Composite: multi-column queries
CREATE INDEX idx_orders_user_date 
ON orders(user_id, created_at DESC);

-- Partial: filtered queries
CREATE INDEX idx_active_users 
ON users(email) WHERE is_active = true;

-- GIN: arrays, JSONB, full-text
CREATE INDEX idx_tags ON posts USING GIN(tags);
```
''',
}

# ============================================================================
# GERADOR DE COMMITS
# ============================================================================

def get_commit_dates():
    """Generate realistic commit dates over 2 years."""
    dates = []
    current = START_DATE
    
    while current <= END_DATE:
        # Skip some days randomly (weekends, vacations)
        if random.random() > 0.3:  # 70% chance of having commits
            # 1-3 commits per active day
            num_commits = random.randint(1, 3) if random.random() > 0.7 else 1
            for _ in range(num_commits):
                # Random hour between 8am and 11pm
                hour = random.randint(8, 23)
                minute = random.randint(0, 59)
                commit_date = current.replace(hour=hour, minute=minute)
                dates.append(commit_date)
        
        # Move 1-3 days forward
        current += timedelta(days=random.randint(1, 3))
    
    return sorted(dates)

def get_phase_for_date(date):
    """Determine which phase a date belongs to."""
    if date < datetime(2024, 5, 1):
        return "python"
    elif date < datetime(2024, 9, 1):
        return "sql"
    elif date < datetime(2025, 1, 1):
        return "frameworks"
    else:
        return "ai-ml"

def get_random_file_for_phase(phase):
    """Get a random file from the phase."""
    phase_files = [f for f in STUDY_CONTENT.keys() if f.startswith(phase)]
    if phase_files:
        return random.choice(phase_files)
    return None

def generate_commit_message(filepath):
    """Generate a realistic commit message."""
    parts = filepath.split("/")
    phase = parts[0]
    topic = parts[-1].replace(".py", "").replace(".sql", "").replace(".yaml", "")
    
    prefixes = [
        "study:", "notes:", "learn:", "add:", "update:", "improve:"
    ]
    
    actions = [
        f"add {topic} notes",
        f"update {topic} examples",
        f"{topic} - new examples",
        f"learning {topic}",
        f"practice {topic}",
        f"refactor {topic} notes",
        f"add comments to {topic}",
    ]
    
    prefix = random.choice(prefixes)
    action = random.choice(actions)
    
    return f"{prefix} {action}"

def create_file_and_commit(filepath, content, date):
    """Create file and commit with specific date."""
    full_path = REPO_PATH / filepath
    full_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write content
    full_path.write_text(content)
    
    # Git add
    subprocess.run(["git", "add", filepath], cwd=REPO_PATH, capture_output=True)
    
    # Git commit with specific date
    date_str = date.strftime("%Y-%m-%dT%H:%M:%S")
    message = generate_commit_message(filepath)
    
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date_str
    env["GIT_COMMITTER_DATE"] = date_str
    
    subprocess.run(
        ["git", "commit", "-m", message],
        cwd=REPO_PATH,
        env=env,
        capture_output=True
    )
    
    return message

def generate_readme():
    """Generate README for the repository."""
    content = '''# 📚 Study Notes

My personal learning journey through Python, SQL, Frameworks, and AI/LLMs.

## 🗂️ Structure

```
study-notes/
├── python/          # Python fundamentals to advanced
├── sql/             # SQL queries and optimization
├── frameworks/      # FastAPI, Docker, Pandas
├── ai-ml/           # LangChain, LangGraph, RAG, Google ADK
└── projects/        # Practice projects
```

## 📅 Learning Path

| Period | Focus | Topics |
|--------|-------|--------|
| Jan-Apr 2024 | 🐍 Python | Basics, OOP, File I/O, Advanced |
| May-Aug 2024 | 🗄️ SQL | Queries, Joins, Window Functions |
| Sep-Dec 2024 | ⚙️ Frameworks | FastAPI, Docker, Pandas |
| Jan 2025+ | 🤖 AI/ML | LangChain, LangGraph, RAG |

## 🎯 Goals

- Document my learning process
- Create reusable code snippets
- Practice clean code principles
- Build a knowledge base

---

*Learning never stops!* 🚀
'''
    return content

def main():
    print("🚀 Starting study-notes generation...")
    
    # Initialize git if needed
    if not (REPO_PATH / ".git").exists():
        subprocess.run(["git", "init"], cwd=REPO_PATH)
    
    # Generate commit dates
    dates = get_commit_dates()
    print(f"📅 Generated {len(dates)} commit dates")
    
    # Track which files have been created
    created_files = set()
    
    # Generate commits
    commit_count = 0
    content_keys = list(STUDY_CONTENT.keys())
    
    for date in dates:
        phase = get_phase_for_date(date)
        
        # Get files for this phase
        phase_files = [f for f in content_keys if f.startswith(phase) and f not in created_files]
        
        if phase_files:
            # Create new file
            filepath = random.choice(phase_files)
            content = STUDY_CONTENT[filepath]
            created_files.add(filepath)
        else:
            # Update existing file (small modification)
            phase_files = [f for f in content_keys if f.startswith(phase)]
            if phase_files:
                filepath = random.choice(phase_files)
                content = STUDY_CONTENT[filepath] + f"\n# Updated: {date.strftime('%Y-%m-%d')}\n"
            else:
                continue
        
        message = create_file_and_commit(filepath, content, date)
        commit_count += 1
        
        if commit_count % 20 == 0:
            print(f"✅ {commit_count} commits created...")
    
    # Create README with today's date
    readme_content = generate_readme()
    (REPO_PATH / "README.md").write_text(readme_content)
    subprocess.run(["git", "add", "README.md"], cwd=REPO_PATH, capture_output=True)
    subprocess.run(["git", "commit", "-m", "docs: add README"], cwd=REPO_PATH, capture_output=True)
    commit_count += 1
    
    print(f"\n🎉 Complete! Created {commit_count} commits")
    print(f"📁 Files created: {len(created_files)}")
    print("\n📤 Next: git push origin main")

if __name__ == "__main__":
    main()
