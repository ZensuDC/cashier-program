"""Payments and change-making."""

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


class PaymentError(Exception):
    pass


@dataclass
class Payment:
    method: str  # only "cash" for now
    tendered: Decimal
    change: Decimal
    change_breakdown: list[tuple[str, int]] = field(default_factory=list)


def make_change(amount: Decimal) -> list[tuple[str, int]]:
    """Break an amount into the fewest bills and coins (greedy works for US currency)."""
    remaining = to_money(amount)
    if remaining < 0:
        raise ValueError("Change cannot be negative")
    breakdown = []
    for name, value in DENOMINATIONS:
        count = int(remaining // value)
        if count:
            breakdown.append((name, count))
            remaining -= value * count
    return breakdown


def pay_cash(total: Decimal, tendered) -> Payment:
    tendered = to_money(tendered)
    if tendered < total:
        raise PaymentError(f"Not enough cash: short by ${total - tendered:.2f}")
    change = tendered - total
    return Payment("cash", tendered, change, make_change(change))
