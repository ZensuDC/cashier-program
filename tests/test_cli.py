from decimal import Decimal

from cashier.cart import Cart
from cashier.cli import handle


def test_scan_and_checkout_flow(catalog, capsys, monkeypatch):
    cart = Cart(tax_rate=Decimal("0"))

    handle("A100 2", cart, catalog)
    handle("e500", cart, catalog)
    assert cart.subtotal == Decimal("5.07")

    monkeypatch.setattr("builtins.input", lambda _: "10")
    handle("pay", cart, catalog)

    out = capsys.readouterr().out
    assert "Change: $4.93" in out
    assert cart.is_empty()


def test_bad_input_does_not_crash(catalog, capsys):
    cart = Cart()
    assert handle("NOPE", cart, catalog) is True
    assert handle("A100 abc", cart, catalog) is True
    assert handle("remove", cart, catalog) is True
    assert handle("quit", cart, catalog) is False
    assert "Error" in capsys.readouterr().out

def test_find_command(catalog, capsys):
    cart = Cart()
    handle("find chi", cart, catalog)
    out = capsys.readouterr().out
    assert "Chips" in out
    handle("find xyz", cart, catalog)
    out = capsys.readouterr().out
    assert "No matches." in out
def test_void_empties_cart(catalog, capsys):
    cart = Cart()

    handle("A100 2", cart, catalog)
    handle("void", cart, catalog)

    assert cart.is_empty()
    assert "Sale voided." in capsys.readouterr().out