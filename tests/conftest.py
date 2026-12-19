from decimal import Decimal

import pytest

from cashier.catalog import Catalog, Product


@pytest.fixture
def catalog():
    return Catalog([
        Product("A100", "Apple", Decimal("0.79"), taxable=False),
        Product("D400", "Coffee", Decimal("8.49"), taxable=True),
        Product("E500", "Chips", Decimal("3.49"), taxable=True),
    ])
