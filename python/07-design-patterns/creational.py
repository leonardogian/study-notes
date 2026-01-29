"""
Python Design Patterns - Creational
Study notes on software design
"""

from abc import ABC, abstractmethod
from typing import Dict, Any
import copy


# ============================================================================
# SINGLETON PATTERN
# ============================================================================

class Singleton:
    """Ensure a class has only one instance."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


class DatabaseConnection(Singleton):
    """Database connection singleton."""
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.connection = None
            self.initialized = True
    
    def connect(self, host: str, port: int) -> None:
        self.connection = f"{host}:{port}"
        print(f"Connected to {self.connection}")


# Thread-safe singleton with decorator
def singleton(cls):
    instances = {}
    
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    
    return get_instance


@singleton
class ConfigManager:
    def __init__(self):
        self.config: Dict[str, Any] = {}


# ============================================================================
# FACTORY PATTERN
# ============================================================================

class Animal(ABC):
    @abstractmethod
    def speak(self) -> str:
        pass


class Dog(Animal):
    def speak(self) -> str:
        return "Woof!"


class Cat(Animal):
    def speak(self) -> str:
        return "Meow!"


class AnimalFactory:
    """Simple Factory pattern."""
    
    @staticmethod
    def create_animal(animal_type: str) -> Animal:
        factories = {
            "dog": Dog,
            "cat": Cat,
        }
        
        if animal_type not in factories:
            raise ValueError(f"Unknown animal: {animal_type}")
        
        return factories[animal_type]()


# Abstract Factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> "Button":
        pass
    
    @abstractmethod
    def create_checkbox(self) -> "Checkbox":
        pass


class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        pass


class Checkbox(ABC):
    @abstractmethod
    def render(self) -> str:
        pass


class WindowsButton(Button):
    def render(self) -> str:
        return "[Windows Button]"


class MacButton(Button):
    def render(self) -> str:
        return "[Mac Button]"


class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()
    
    def create_checkbox(self) -> "Checkbox":
        pass  # Similar implementation


# ============================================================================
# BUILDER PATTERN
# ============================================================================

class Computer:
    """Complex object to build."""
    
    def __init__(self):
        self.cpu: str = ""
        self.ram: int = 0
        self.storage: int = 0
        self.gpu: str = ""
    
    def __str__(self) -> str:
        return f"Computer(CPU={self.cpu}, RAM={self.ram}GB, Storage={self.storage}GB, GPU={self.gpu})"


class ComputerBuilder:
    """Builder for Computer objects."""
    
    def __init__(self):
        self._computer = Computer()
    
    def set_cpu(self, cpu: str) -> "ComputerBuilder":
        self._computer.cpu = cpu
        return self
    
    def set_ram(self, ram: int) -> "ComputerBuilder":
        self._computer.ram = ram
        return self
    
    def set_storage(self, storage: int) -> "ComputerBuilder":
        self._computer.storage = storage
        return self
    
    def set_gpu(self, gpu: str) -> "ComputerBuilder":
        self._computer.gpu = gpu
        return self
    
    def build(self) -> Computer:
        return self._computer


# Director for common configurations
class ComputerDirector:
    @staticmethod
    def build_gaming_pc(builder: ComputerBuilder) -> Computer:
        return (builder
                .set_cpu("Intel i9")
                .set_ram(32)
                .set_storage(2000)
                .set_gpu("RTX 4090")
                .build())
    
    @staticmethod
    def build_office_pc(builder: ComputerBuilder) -> Computer:
        return (builder
                .set_cpu("Intel i5")
                .set_ram(16)
                .set_storage(512)
                .set_gpu("Integrated")
                .build())


# ============================================================================
# PROTOTYPE PATTERN
# ============================================================================

class Prototype(ABC):
    @abstractmethod
    def clone(self) -> "Prototype":
        pass


class Document(Prototype):
    """Clonable document."""
    
    def __init__(self, title: str, content: str):
        self.title = title
        self.content = content
        self.metadata: Dict[str, Any] = {}
    
    def clone(self) -> "Document":
        # Deep copy to avoid shared references
        cloned = copy.deepcopy(self)
        return cloned


# Usage examples
if __name__ == "__main__":
    # Singleton
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    print(f"Same instance: {db1 is db2}")  # True
    
    # Factory
    dog = AnimalFactory.create_animal("dog")
    print(dog.speak())
    
    # Builder
    gaming_pc = ComputerDirector.build_gaming_pc(ComputerBuilder())
    print(gaming_pc)
    
    # Prototype
    original = Document("Report", "Content here")
    original.metadata["author"] = "Leo"
    cloned = original.clone()
    cloned.title = "Report Copy"
    print(f"Original: {original.title}, Clone: {cloned.title}")
