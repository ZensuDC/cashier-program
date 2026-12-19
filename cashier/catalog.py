"""Product catalog loaded from a CSV file."""

import csv
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

from .money import to_money


@dataclass
class Product:
    sku: str
    name: str
    price: Decimal
    taxable: bool = True


class Catalog:
    def __init__(self, products=None):
        self._products = {}  # item code -> Product
        for product in products or []:
            self.add(product)

    def add(self, product: Product) -> None:
        if product.price < 0:
            raise ValueError(f"Price cannot be negative: {product.sku}")
        self._products[product.sku.upper()] = product

    def get(self, sku: str) -> Product:
        try:
            return self._products[sku.strip().upper()]
        except KeyError:
            raise KeyError(f"Unknown item code: {sku}") from None

    def search(self, text: str) -> list[Product]:
        text = text.lower()
        return [p for p in self._products.values() if text in p.name.lower()]

    def all_products(self) -> list[Product]:
        """Every product, sorted by item code."""
        return sorted(self._products.values(), key=lambda p: p.sku)

    @classmethod
    def from_csv(cls, path: str | Path) -> "Catalog":
        """Load a catalog from a CSV with columns sku,name,price,taxable."""
        with open(path, newline="", encoding="utf-8") as f:
            products = [
                Product(
                    sku=row["sku"].strip().upper(),
                    name=row["name"].strip(),
                    price=to_money(row["price"]),
                    taxable=row.get("taxable", "yes").strip().lower() in ("yes", "true", "1"),
                )
                for row in csv.DictReader(f)
            ]
        return cls(products)
