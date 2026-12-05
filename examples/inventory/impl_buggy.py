"""A plausible but WRONG implementation of examples/inventory/spec.yaml.

Seeded bugs:
  1. reserve() checks the request against on-hand stock instead of the available
     stock, so the same units can be reserved twice ("double booking").
  2. ship() decrements on-hand stock *before* validating the request, so a
     rejected shipment still changes the state (violates REQ-INV-009).
"""


class InventoryError(Exception):
    pass


class OutOfStockError(InventoryError):
    pass


class InvalidOperationError(InventoryError):
    pass


class Inventory:
    def __init__(self) -> None:
        self._on_hand: dict[str, int] = {}
        self._reserved: dict[str, int] = {}

    def receive(self, sku: str, qty: int) -> None:
        if qty < 1:
            raise ValueError("qty must be positive")
        self._on_hand[sku] = self._on_hand.get(sku, 0) + qty

    def reserve(self, sku: str, qty: int) -> int:
        if qty < 1:
            raise ValueError("qty must be positive")
        if qty > self._on_hand.get(sku, 0):  # BUG 1: should compare with available stock
            raise OutOfStockError(sku)
        self._reserved[sku] = self._reserved.get(sku, 0) + qty
        return self._on_hand[sku] - self._reserved[sku]

    def release(self, sku: str, qty: int) -> None:
        if qty < 1:
            raise ValueError("qty must be positive")
        if qty > self._reserved.get(sku, 0):
            raise InvalidOperationError(sku)
        self._reserved[sku] -= qty

    def ship(self, sku: str, qty: int) -> None:
        if qty < 1:
            raise ValueError("qty must be positive")
        self._on_hand[sku] = self._on_hand.get(sku, 0) - qty  # BUG 2: mutates before validation
        if qty > self._reserved.get(sku, 0):
            raise InvalidOperationError(sku)
        self._reserved[sku] -= qty

    def snapshot(self) -> dict:
        return {
            "on_hand": dict(self._on_hand),
            "reserved": dict(self._reserved),
            "available": {s: n - self._reserved.get(s, 0) for s, n in self._on_hand.items()},
        }
