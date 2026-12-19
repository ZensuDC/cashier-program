from decimal import Decimal

import pytest

from cashier.cart import Cart


def test_adding_same_item_combines_lines(catalog):
    cart = Cart()
    cart.add(catalog.get("A100"), 2)
    cart.add(catalog.get("A100"))
    assert len(cart.items) == 1
    assert cart.items[0].quantity == 3
    assert cart.subtotal == Decimal("2.37")


def test_quantity_must_be_positive(catalog):
    with pytest.raises(ValueError):
        Cart().add(catalog.get("A100"), 0)


def test_remove_some_and_all(catalog):
    cart = Cart()
    cart.add(catalog.get("A100"), 5)
    cart.remove("A100", 2)
    assert cart.items[0].quantity == 3
    cart.remove("a100")
    assert cart.is_empty()


def test_remove_missing_item(catalog):
    with pytest.raises(KeyError):
        Cart().remove("A100")


def test_tax_only_on_taxable_items(catalog):
    cart = Cart(tax_rate=Decimal("0.10"))
    cart.add(catalog.get("A100"))  # 0.79, not taxed
    cart.add(catalog.get("D400"))  # 8.49, taxed
    assert cart.tax == Decimal("0.85")
    assert cart.total == Decimal("10.13")


def test_empty_cart_totals_are_zero():
    cart = Cart()
    assert cart.subtotal == cart.tax == cart.total == Decimal("0.00")
