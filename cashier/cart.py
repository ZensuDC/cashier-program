"""Shopping cart: line items and sales tax."""

from dataclasses import dataclass
from decimal import Decimal

from .catalog import Product
from .money import to_money


@dataclass
class LineItem:
    product: Product
    quantity: int

    @property
    def total(self) -> Decimal:
        return to_money(self.product.price * self.quantity)


class Cart:
    def __init__(self, tax_rate: Decimal = Decimal("0.06625")):
        if tax_rate < 0:
            raise ValueError("Tax rate cannot be negative")
        self.tax_rate = Decimal(tax_rate)
        self._items = {}  # item code -> LineItem

    def add(self, product: Product, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1")
        if product.sku in self._items:
            self._items[product.sku].quantity += quantity
        else:
            self._items[product.sku] = LineItem(product, quantity)

    def remove(self, sku: str, quantity: int | None = None) -> None:
        """Remove some or all of an item. quantity=None removes the whole line."""
        sku = sku.strip().upper()
        if sku not in self._items:
            raise KeyError(f"{sku} is not in the cart")
        line = self._items[sku]
        if quantity is None or quantity >= line.quantity:
            del self._items[sku]
        elif quantity <= 0:
            raise ValueError("Quantity must be at least 1")
        else:
            line.quantity -= quantity

    def clear(self) -> None:
        self._items.clear()

    @property
    def items(self) -> list[LineItem]:
        return list(self._items.values())

    def is_empty(self) -> bool:
        return not self._items

    @property
    def subtotal(self) -> Decimal:
        return to_money(sum((line.total for line in self._items.values()), Decimal("0")))

    @property
    def tax(self) -> Decimal:
        """Tax is charged only on taxable items."""
        taxable = sum(
            (line.total for line in self._items.values() if line.product.taxable),
            Decimal("0"),
        )
        return to_money(taxable * self.tax_rate)

    @property
    def total(self) -> Decimal:
        return to_money(self.subtotal + self.tax)
