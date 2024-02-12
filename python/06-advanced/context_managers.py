"""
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

# Updated: 2024-02-11
