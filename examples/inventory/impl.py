"""Reference implementation of examples/inventory/spec.yaml (correct)."""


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

    @staticmethod
    def _check_qty(qty: int) -> None:
        if qty < 1:
            raise ValueError(f"quantity must be >= 1: {qty}")

    def available(self, sku: str) -> int:
        return self._on_hand.get(sku, 0) - self._reserved.get(sku, 0)

    def receive(self, sku: str, qty: int) -> None:
        self._check_qty(qty)
        self._on_hand[sku] = self._on_hand.get(sku, 0) + qty

    def reserve(self, sku: str, qty: int) -> int:
        self._check_qty(qty)
        if qty > self.available(sku):
            raise OutOfStockError(f"{sku}: requested {qty}, available {self.available(sku)}")
        self._reserved[sku] = self._reserved.get(sku, 0) + qty
        return self.available(sku)

    def release(self, sku: str, qty: int) -> None:
        self._check_qty(qty)
        if qty > self._reserved.get(sku, 0):
            raise InvalidOperationError(f"{sku}: cannot release {qty}, reserved {self._reserved.get(sku, 0)}")
        self._reserved[sku] -= qty

    def ship(self, sku: str, qty: int) -> None:
        self._check_qty(qty)
        if qty > self._reserved.get(sku, 0):
            raise InvalidOperationError(f"{sku}: cannot ship {qty}, reserved {self._reserved.get(sku, 0)}")
        self._reserved[sku] -= qty
        self._on_hand[sku] -= qty

    def snapshot(self) -> dict:
        return {
            "on_hand": dict(self._on_hand),
            "reserved": dict(self._reserved),
            "available": {sku: self.available(sku) for sku in self._on_hand},
        }
