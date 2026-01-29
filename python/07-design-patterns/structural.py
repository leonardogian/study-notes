"""
Python Design Patterns - Structural
Study notes on software architecture
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from functools import lru_cache


# ============================================================================
# ADAPTER PATTERN
# ============================================================================

class EuropeanSocket:
    """Existing interface (Adaptee)."""
    
    def voltage(self) -> int:
        return 220
    
    def plug_type(self) -> str:
        return "Type C"


class USASocket:
    """Target interface."""
    
    def voltage(self) -> int:
        return 110
    
    def plug_type(self) -> str:
        return "Type A"


class SocketAdapter(USASocket):
    """Adapter to use European socket as USA socket."""
    
    def __init__(self, european_socket: EuropeanSocket):
        self._socket = european_socket
    
    def voltage(self) -> int:
        # Convert voltage
        return self._socket.voltage() // 2
    
    def plug_type(self) -> str:
        return f"Adapted from {self._socket.plug_type()}"


# ============================================================================
# DECORATOR PATTERN
# ============================================================================

class Coffee(ABC):
    @abstractmethod
    def cost(self) -> float:
        pass
    
    @abstractmethod
    def description(self) -> str:
        pass


class SimpleCoffee(Coffee):
    def cost(self) -> float:
        return 2.0
    
    def description(self) -> str:
        return "Simple coffee"


class CoffeeDecorator(Coffee):
    """Base decorator."""
    
    def __init__(self, coffee: Coffee):
        self._coffee = coffee
    
    def cost(self) -> float:
        return self._coffee.cost()
    
    def description(self) -> str:
        return self._coffee.description()


class MilkDecorator(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.5
    
    def description(self) -> str:
        return f"{self._coffee.description()}, with milk"


class SugarDecorator(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.2
    
    def description(self) -> str:
        return f"{self._coffee.description()}, with sugar"


# ============================================================================
# FACADE PATTERN
# ============================================================================

class CPU:
    def freeze(self) -> None:
        print("CPU: Freezing...")
    
    def jump(self, address: int) -> None:
        print(f"CPU: Jumping to {address}")
    
    def execute(self) -> None:
        print("CPU: Executing...")


class Memory:
    def load(self, address: int, data: bytes) -> None:
        print(f"Memory: Loading data at {address}")


class HardDrive:
    def read(self, sector: int, size: int) -> bytes:
        print(f"HardDrive: Reading sector {sector}")
        return b"boot_data"


class ComputerFacade:
    """Facade for computer subsystems."""
    
    def __init__(self):
        self._cpu = CPU()
        self._memory = Memory()
        self._hard_drive = HardDrive()
    
    def start(self) -> None:
        """Simple interface to start computer."""
        self._cpu.freeze()
        boot_data = self._hard_drive.read(0, 1024)
        self._memory.load(0, boot_data)
        self._cpu.jump(0)
        self._cpu.execute()
        print("Computer started successfully!")


# ============================================================================
# PROXY PATTERN
# ============================================================================

class Image(ABC):
    @abstractmethod
    def display(self) -> None:
        pass


class RealImage(Image):
    """Resource-intensive object."""
    
    def __init__(self, filename: str):
        self._filename = filename
        self._load_from_disk()
    
    def _load_from_disk(self) -> None:
        print(f"Loading image: {self._filename}")
    
    def display(self) -> None:
        print(f"Displaying: {self._filename}")


class ImageProxy(Image):
    """Lazy loading proxy."""
    
    def __init__(self, filename: str):
        self._filename = filename
        self._real_image: RealImage | None = None
    
    def display(self) -> None:
        if self._real_image is None:
            self._real_image = RealImage(self._filename)
        self._real_image.display()


# Caching proxy with functools
class DataService:
    @lru_cache(maxsize=100)
    def fetch_data(self, key: str) -> Dict[str, Any]:
        print(f"Fetching data for: {key}")
        return {"key": key, "value": "data"}


# ============================================================================
# COMPOSITE PATTERN
# ============================================================================

class FileSystemComponent(ABC):
    @abstractmethod
    def get_size(self) -> int:
        pass
    
    @abstractmethod
    def display(self, indent: int = 0) -> None:
        pass


class File(FileSystemComponent):
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size
    
    def get_size(self) -> int:
        return self.size
    
    def display(self, indent: int = 0) -> None:
        print(" " * indent + f"📄 {self.name} ({self.size} bytes)")


class Directory(FileSystemComponent):
    def __init__(self, name: str):
        self.name = name
        self._children: List[FileSystemComponent] = []
    
    def add(self, component: FileSystemComponent) -> None:
        self._children.append(component)
    
    def remove(self, component: FileSystemComponent) -> None:
        self._children.remove(component)
    
    def get_size(self) -> int:
        return sum(child.get_size() for child in self._children)
    
    def display(self, indent: int = 0) -> None:
        print(" " * indent + f"📁 {self.name}/")
        for child in self._children:
            child.display(indent + 2)


# Usage
if __name__ == "__main__":
    # Adapter
    eu_socket = EuropeanSocket()
    adapter = SocketAdapter(eu_socket)
    print(f"Adapted voltage: {adapter.voltage()}V")
    
    # Decorator
    coffee = SimpleCoffee()
    coffee = MilkDecorator(coffee)
    coffee = SugarDecorator(coffee)
    print(f"{coffee.description()}: ${coffee.cost()}")
    
    # Facade
    computer = ComputerFacade()
    computer.start()
    
    # Proxy
    image = ImageProxy("photo.jpg")
    print("Image created, not loaded yet")
    image.display()  # Now loads
    
    # Composite
    root = Directory("root")
    docs = Directory("docs")
    docs.add(File("readme.md", 1024))
    docs.add(File("guide.pdf", 2048))
    root.add(docs)
    root.add(File("main.py", 512))
    root.display()
    print(f"Total size: {root.get_size()} bytes")
