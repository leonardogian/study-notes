"""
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

# Updated: 2024-04-14
