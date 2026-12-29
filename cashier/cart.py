"""Shopping cart: line items and sales tax."""

# this is where the subtotal, tax and total get worked out
# money.py only rounds, payment.py only does the change
from dataclasses import dataclass
from decimal import Decimal

from .catalog import Product
from .money import to_money


# one line in the cart, like 3 apples
@dataclass
class LineItem:
    product: Product
    quantity: int

    # @property means you can write line.total, no () needed
    @property
    def total(self) -> Decimal:
        return to_money(self.product.price * self.quantity)


# the customer's cart. keeps track of the items and does the math
class Cart:
    # 0.06625 = 6.625%, NJ sales tax
    def __init__(self, tax_rate: Decimal = Decimal("0.06625")):
        if tax_rate < 0:
            raise ValueError("Tax rate cannot be negative")
        self.tax_rate = Decimal(tax_rate)
        self._items = {}  # item code -> LineItem

    # puts an item in the cart, 1 unless you say how many
    def add(self, product: Product, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1")
        # scan the same thing twice and it goes to x2, not a second line
        if product.sku in self._items:
            self._items[product.sku].quantity += quantity
        else:
            self._items[product.sku] = LineItem(product, quantity)

    # takes an item off, either some of it or all of it
    def remove(self, sku: str, quantity: int | None = None) -> None:
        """Remove some or all of an item. quantity=None removes the whole line."""
        sku = sku.strip().upper()
        if sku not in self._items:
            raise KeyError(f"{sku} is not in the cart")
        line = self._items[sku]
        # no number typed, or more than we have, so take the whole line off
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

    # price of everything before tax
    @property
    def subtotal(self) -> Decimal:
        return to_money(sum((line.total for line in self._items.values()), Decimal("0")))

    # how much tax to add on
    @property
    def tax(self) -> Decimal:
        """Tax is charged only on taxable items."""
        # only add up the stuff that gets taxed (apples don't, soda does)
        taxable = sum(
            (line.total for line in self._items.values() if line.product.taxable),
            Decimal("0"),
        )
        return to_money(taxable * self.tax_rate)

    # what the customer actually pays
    @property
    def total(self) -> Decimal:
        return to_money(self.subtotal + self.tax)
