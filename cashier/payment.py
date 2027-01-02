"""Payments and change-making."""

# takes the cash and works out the change. the total comes from cart.py
from dataclasses import dataclass, field
from decimal import Decimal

from .money import to_money

# US bills and coins, largest first.
DENOMINATIONS = [
    ("$100 bill", Decimal("100")),
    ("$50 bill", Decimal("50")),
    ("$20 bill", Decimal("20")),
    ("$10 bill", Decimal("10")),
    ("$5 bill", Decimal("5")),
    ("$1 bill", Decimal("1")),
    ("quarter", Decimal("0.25")),
    ("dime", Decimal("0.10")),
    ("nickel", Decimal("0.05")),
    ("penny", Decimal("0.01")),
]


# our own error for when they don't give enough cash
class PaymentError(Exception):
    pass


# holds the info from one payment: cash given, change, which bills and coins
@dataclass
class Payment:
    method: str  # "cash" or "card"
    # tendered = the cash they handed over
    tendered: Decimal
    change: Decimal
    change_breakdown: list[tuple[str, int]] = field(default_factory=list)


# figures out which bills and coins to give back
def make_change(amount: Decimal) -> list[tuple[str, int]]:
    """Break an amount into the fewest bills and coins (greedy works for US currency)."""
    remaining = to_money(amount)
    if remaining < 0:
        raise ValueError("Change cannot be negative")
    breakdown = []
    # start with the biggest bill and work down
    # $6.30 = one $5, one $1, a quarter and a nickel
    for name, value in DENOMINATIONS:
        # how many of this one fit? // drops the leftover part
        count = int(remaining // value)
        if count:
            breakdown.append((name, count))
            remaining -= value * count
    return breakdown


# checks they gave enough, then works out the change
def pay_cash(total: Decimal, tendered) -> Payment:
    tendered = to_money(tendered)
    if tendered < total:
        raise PaymentError(f"Not enough cash: short by ${total - tendered:.2f}")
    change = tendered - total
    return Payment("cash", tendered, change, make_change(change))


# checks the card number is 16 digits. card pays the exact total, so no change
def pay_card(total: Decimal, card_number: str) -> Payment:
    # people type cards like "1234 5678 1234 5678", so take out the spaces
    card_number = card_number.replace(" ", "")
    if len(card_number) != 16 or not card_number.isdigit():
        raise PaymentError("Card number must be 16 digits")
    return Payment("card", total, Decimal("0.00"), [])
