"""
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

# Updated: 2024-02-14
