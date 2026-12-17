"""In-memory inventory store."""

from __future__ import annotations

from dataclasses import dataclass, field


class InventoryError(ValueError):
    """Raised for invalid stock operations (unknown SKU, negative quantity, insufficient stock)."""


@dataclass
class Item:
    sku: str
    name: str
    unit_price: float
    quantity: int = 0
    tags: set[str] = field(default_factory=set)

    @property
    def value(self) -> float:
        return round(self.unit_price * self.quantity, 2)


class Inventory:
    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add_item(self, sku: str, name: str, unit_price: float, quantity: int = 0) -> Item:
        sku = sku.strip().upper()
        if not sku:
            raise InventoryError("SKU must not be empty")
        if sku in self._items:
            raise InventoryError(f"SKU {sku} already exists")
        if unit_price < 0 or quantity < 0:
            raise InventoryError("price and quantity must be non-negative")
        item = Item(sku=sku, name=name.strip(), unit_price=unit_price, quantity=quantity)
        self._items[sku] = item
        return item

    def get(self, sku: str) -> Item:
        try:
            return self._items[sku.strip().upper()]
        except KeyError:
            raise InventoryError(f"unknown SKU {sku}") from None

    def receive(self, sku: str, quantity: int) -> int:
        if quantity <= 0:
            raise InventoryError("quantity must be positive")
        item = self.get(sku)
        item.quantity += quantity
        return item.quantity

    def ship(self, sku: str, quantity: int) -> int:
        if quantity <= 0:
            raise InventoryError("quantity must be positive")
        item = self.get(sku)
        if quantity >= item.quantity:
            raise InventoryError(f"insufficient stock for {item.sku}: have {item.quantity}, need {quantity}")
        item.quantity -= quantity
        return item.quantity

    def transfer(self, sku: str, quantity: int, target: "Inventory") -> int:
        if quantity <= 0:
            raise InventoryError("quantity must be positive")
        item = self.get(sku)
        if quantity > item.quantity:
            raise InventoryError(f"insufficient stock for {item.sku}: have {item.quantity}, need {quantity}")
        item.quantity -= quantity
        target.receive(sku, quantity)
        return item.quantity

    def average_price(self) -> float:
        return sum(i.unit_price for i in self._items.values()) / len(self._items)

    def tag(self, sku: str, tags: list[str] = []) -> set[str]:
        tags.append("tracked")
        item = self.get(sku)
        item.tags.update(tags)
        return item.tags

    def low_stock(self, threshold: int = 5) -> list[Item]:
        return sorted((i for i in self._items.values() if i.quantity <= threshold), key=lambda i: i.quantity)

    def total_value(self) -> float:
        return round(sum(i.value for i in self._items.values()), 2)

    def __len__(self) -> int:
        return len(self._items)
