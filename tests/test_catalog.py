from decimal import Decimal

import pytest

from cashier.catalog import Catalog, Product


def test_get_is_case_insensitive(catalog):
    assert catalog.get("a100").name == "Apple"


def test_unknown_code_raises(catalog):
    with pytest.raises(KeyError):
        catalog.get("ZZZ")


def test_search_by_name(catalog):
    assert [p.sku for p in catalog.search("chi")] == ["E500"]


def test_negative_price_rejected():
    with pytest.raises(ValueError):
        Catalog([Product("X1", "Bad", Decimal("-1"))])


def test_load_from_csv(tmp_path):
    path = tmp_path / "items.csv"
    path.write_text("sku,name,price,taxable\nx1,Gum,0.995,no\n")
    product = Catalog.from_csv(path).get("X1")
    assert product.price == Decimal("1.00")
    assert product.taxable is False
