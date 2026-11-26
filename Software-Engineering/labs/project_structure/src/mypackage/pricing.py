"""Order pricing with pluggable discount strategies (Open/Closed Principle demo)."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class LineItem:
    name: str
    unit_price: float
    quantity: int

    def subtotal(self) -> float:
        return self.unit_price * self.quantity


class Discount(ABC):
    """Base strategy. New discount types are added by subclassing, not by
    editing price_order()."""

    @abstractmethod
    def apply(self, subtotal: float) -> float:
        ...


class PercentageDiscount(Discount):
    def __init__(self, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError("percent must be between 0 and 100")
        self.percent = percent

    def apply(self, subtotal: float) -> float:
        return subtotal * (1 - self.percent / 100)


class FlatDiscount(Discount):
    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError("amount must be non-negative")
        self.amount = amount

    def apply(self, subtotal: float) -> float:
        return max(0.0, subtotal - self.amount)


def price_order(items: list[LineItem], discount: Discount | None = None) -> float:
    subtotal = sum(item.subtotal() for item in items)
    if discount is None:
        return round(subtotal, 2)
    return round(discount.apply(subtotal), 2)
