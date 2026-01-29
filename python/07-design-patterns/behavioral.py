"""
Python Design Patterns - Behavioral
Study notes on object interaction
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Callable, Optional
from dataclasses import dataclass
from enum import Enum, auto


# ============================================================================
# OBSERVER PATTERN
# ============================================================================

class Observer(ABC):
    @abstractmethod
    def update(self, message: str) -> None:
        pass


class Subject:
    """Observable subject."""
    
    def __init__(self):
        self._observers: List[Observer] = []
    
    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)
    
    def detach(self, observer: Observer) -> None:
        self._observers.remove(observer)
    
    def notify(self, message: str) -> None:
        for observer in self._observers:
            observer.update(message)


class NewsAgency(Subject):
    def publish_news(self, news: str) -> None:
        print(f"Publishing: {news}")
        self.notify(news)


class NewsSubscriber(Observer):
    def __init__(self, name: str):
        self.name = name
    
    def update(self, message: str) -> None:
        print(f"{self.name} received: {message}")


# ============================================================================
# STRATEGY PATTERN
# ============================================================================

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number: str):
        self.card_number = card_number
    
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount} with credit card {self.card_number[-4:]}")


class PayPalPayment(PaymentStrategy):
    def __init__(self, email: str):
        self.email = email
    
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount} via PayPal ({self.email})")


class PixPayment(PaymentStrategy):
    def __init__(self, key: str):
        self.key = key
    
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount} via PIX to {self.key}")


class ShoppingCart:
    def __init__(self):
        self.items: List[tuple] = []
        self._payment_strategy: Optional[PaymentStrategy] = None
    
    def add_item(self, name: str, price: float) -> None:
        self.items.append((name, price))
    
    def set_payment_strategy(self, strategy: PaymentStrategy) -> None:
        self._payment_strategy = strategy
    
    def checkout(self) -> None:
        total = sum(price for _, price in self.items)
        if self._payment_strategy:
            self._payment_strategy.pay(total)
        else:
            raise ValueError("No payment strategy set")


# ============================================================================
# COMMAND PATTERN
# ============================================================================

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        pass
    
    @abstractmethod
    def undo(self) -> None:
        pass


class Light:
    def __init__(self, location: str):
        self.location = location
        self.is_on = False
    
    def turn_on(self) -> None:
        self.is_on = True
        print(f"{self.location} light is ON")
    
    def turn_off(self) -> None:
        self.is_on = False
        print(f"{self.location} light is OFF")


class LightOnCommand(Command):
    def __init__(self, light: Light):
        self._light = light
    
    def execute(self) -> None:
        self._light.turn_on()
    
    def undo(self) -> None:
        self._light.turn_off()


class LightOffCommand(Command):
    def __init__(self, light: Light):
        self._light = light
    
    def execute(self) -> None:
        self._light.turn_off()
    
    def undo(self) -> None:
        self._light.turn_on()


class RemoteControl:
    def __init__(self):
        self._history: List[Command] = []
    
    def execute(self, command: Command) -> None:
        command.execute()
        self._history.append(command)
    
    def undo_last(self) -> None:
        if self._history:
            command = self._history.pop()
            command.undo()


# ============================================================================
# STATE PATTERN
# ============================================================================

class OrderState(ABC):
    @abstractmethod
    def next(self, order: "Order") -> None:
        pass
    
    @abstractmethod
    def prev(self, order: "Order") -> None:
        pass
    
    @abstractmethod
    def status(self) -> str:
        pass


class PendingState(OrderState):
    def next(self, order: "Order") -> None:
        order.state = ProcessingState()
    
    def prev(self, order: "Order") -> None:
        print("Already at initial state")
    
    def status(self) -> str:
        return "PENDING"


class ProcessingState(OrderState):
    def next(self, order: "Order") -> None:
        order.state = ShippedState()
    
    def prev(self, order: "Order") -> None:
        order.state = PendingState()
    
    def status(self) -> str:
        return "PROCESSING"


class ShippedState(OrderState):
    def next(self, order: "Order") -> None:
        order.state = DeliveredState()
    
    def prev(self, order: "Order") -> None:
        order.state = ProcessingState()
    
    def status(self) -> str:
        return "SHIPPED"


class DeliveredState(OrderState):
    def next(self, order: "Order") -> None:
        print("Order already delivered")
    
    def prev(self, order: "Order") -> None:
        print("Cannot revert delivered order")
    
    def status(self) -> str:
        return "DELIVERED"


class Order:
    def __init__(self):
        self.state: OrderState = PendingState()
    
    def next_state(self) -> None:
        self.state.next(self)
    
    def prev_state(self) -> None:
        self.state.prev(self)
    
    def get_status(self) -> str:
        return self.state.status()


# ============================================================================
# TEMPLATE METHOD PATTERN
# ============================================================================

class DataProcessor(ABC):
    """Template method pattern."""
    
    def process(self) -> None:
        """Template method - defines the algorithm skeleton."""
        self.read_data()
        self.transform_data()
        self.validate_data()
        self.save_data()
    
    @abstractmethod
    def read_data(self) -> None:
        pass
    
    @abstractmethod
    def transform_data(self) -> None:
        pass
    
    def validate_data(self) -> None:
        """Default implementation."""
        print("Validating data...")
    
    @abstractmethod
    def save_data(self) -> None:
        pass


class CSVProcessor(DataProcessor):
    def read_data(self) -> None:
        print("Reading CSV file...")
    
    def transform_data(self) -> None:
        print("Transforming CSV data...")
    
    def save_data(self) -> None:
        print("Saving to database...")


class JSONProcessor(DataProcessor):
    def read_data(self) -> None:
        print("Reading JSON file...")
    
    def transform_data(self) -> None:
        print("Transforming JSON data...")
    
    def save_data(self) -> None:
        print("Saving to API...")


# Usage
if __name__ == "__main__":
    # Observer
    print("=== Observer Pattern ===")
    agency = NewsAgency()
    sub1 = NewsSubscriber("Alice")
    sub2 = NewsSubscriber("Bob")
    agency.attach(sub1)
    agency.attach(sub2)
    agency.publish_news("Breaking news!")
    
    # Strategy
    print("\n=== Strategy Pattern ===")
    cart = ShoppingCart()
    cart.add_item("Laptop", 1000)
    cart.add_item("Mouse", 50)
    cart.set_payment_strategy(PixPayment("leo@email.com"))
    cart.checkout()
    
    # Command
    print("\n=== Command Pattern ===")
    living_room = Light("Living Room")
    remote = RemoteControl()
    remote.execute(LightOnCommand(living_room))
    remote.execute(LightOffCommand(living_room))
    remote.undo_last()
    
    # State
    print("\n=== State Pattern ===")
    order = Order()
    print(f"Status: {order.get_status()}")
    order.next_state()
    print(f"Status: {order.get_status()}")
    order.next_state()
    print(f"Status: {order.get_status()}")
    
    # Template Method
    print("\n=== Template Method ===")
    csv_processor = CSVProcessor()
    csv_processor.process()
