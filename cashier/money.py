"""Money helpers. All amounts are Decimal, never float, to avoid rounding errors."""

# just rounds money and makes it look nice. the total gets added up in cart.py
# using Decimal because floats get weird: 0.1 + 0.2 = 0.30000000000000004
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


# rounds a number to 2 decimals
def to_money(value) -> Decimal:
    """Convert a number or string to a Decimal rounded to the cent."""
    # half a cent rounds up, so 1.005 turns into 1.01
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


# turns 1234.5 into $1,234.50 for printing
def fmt(amount: Decimal) -> str:
    """Format an amount as dollars, e.g. -$1.50 or $12.00."""
    # puts the minus before the $, so -$1.50 and not $-1.50
    sign = "-" if amount < 0 else ""
    return f"{sign}${abs(amount):,.2f}"
