"""Product catalog loaded from a CSV file."""

# everything the store sells. what the customer is buying is in cart.py
import csv
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

from .money import to_money


# one thing the store sells: its code, name, price, and if it's taxed
@dataclass
class Product:
    # sku = the item code, like A100
    sku: str
    name: str
    price: Decimal
    taxable: bool = True


# the full list of products, so we can look them up
class Catalog:
    def __init__(self, products=None):
        self._products = {}  # item code -> Product
        for product in products or []:
            self.add(product)

    def add(self, product: Product) -> None:
        if product.price < 0:
            raise ValueError(f"Price cannot be negative: {product.sku}")
        # codes are saved in caps so a100 and A100 both work
        self._products[product.sku.upper()] = product

    # find one product by its code, error if there's no match
    def get(self, sku: str) -> Product:
        try:
            return self._products[sku.strip().upper()]
        except KeyError:
            raise KeyError(f"Unknown item code: {sku}") from None

    # find products by name, this is what the find command uses
    def search(self, text: str) -> list[Product]:
        # lowercase both so MILK still finds Whole Milk
        text = text.lower()
        return [p for p in self._products.values() if text in p.name.lower()]

    def all_products(self) -> list[Product]:
        """Every product, sorted by item code."""
        return sorted(self._products.values(), key=lambda p: p.sku)

    # makes the catalog by reading the csv file
    @classmethod
    def from_csv(cls, path: str | Path) -> "Catalog":
        """Load a catalog from a CSV with columns sku,name,price,taxable."""
        # each row in the csv turns into one Product
        with open(path, newline="", encoding="utf-8") as f:
            products = [
                Product(
                    sku=row["sku"].strip().upper(),
                    name=row["name"].strip(),
                    price=to_money(row["price"]),
                    # the csv only has text, so turn yes/no into True/False
                    taxable=row.get("taxable", "yes").strip().lower() in ("yes", "true", "1"),
                )
                for row in csv.DictReader(f)
            ]
        return cls(products)
