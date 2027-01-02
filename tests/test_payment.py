from decimal import Decimal

import pytest

from cashier.payment import PaymentError, make_change, pay_card, pay_cash


def test_cash_change():
    payment = pay_cash(Decimal("13.37"), "20")
    assert payment.change == Decimal("6.63")
    assert payment.change_breakdown == [
        ("$5 bill", 1), ("$1 bill", 1), ("quarter", 2), ("dime", 1), ("penny", 3),
    ]


def test_exact_cash_gives_no_change():
    payment = pay_cash(Decimal("5.00"), "5")
    assert payment.change == 0
    assert payment.change_breakdown == []


def test_not_enough_cash():
    with pytest.raises(PaymentError):
        pay_cash(Decimal("10.00"), "9.99")


def test_make_change_large_amount():
    assert make_change(Decimal("186.41")) == [
        ("$100 bill", 1), ("$50 bill", 1), ("$20 bill", 1), ("$10 bill", 1),
        ("$5 bill", 1), ("$1 bill", 1), ("quarter", 1), ("dime", 1),
        ("nickel", 1), ("penny", 1),
    ]


def test_card_charges_exact_total():
    python -m pytest
    python -m pytestpayment = pay_card(Decimal("5.00"), "1234123412341234")
    assert payment.method == "card"
    assert payment.change == Decimal("0.00")


def test_short_card_number_is_refused():
    with pytest.raises(PaymentError):
        pay_card(Decimal("5.00"), "1234")
