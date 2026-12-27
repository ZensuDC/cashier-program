"""Interactive terminal cashier."""

import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .cart import Cart
from .catalog import Catalog
from .money import fmt
from .payment import PaymentError, pay_cash

DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "data" / "catalog.csv"

HELP = """
Commands:
  <code> [qty]         add an item, e.g.  A100   or   A100 3
  list                 show all products
  find <text>          search for products by name
  remove <code> [qty]  remove an item (all of it if no qty)
  cart                 show the cart
  pay                  take cash payment
  help                 show this list
  quit                 exit
"""


def show_cart(cart: Cart) -> None:
    if cart.is_empty():
        print("Cart is empty.")
        return
    for line in cart.items:
        print(f"  {line.product.sku:<6} {line.product.name:<22} x{line.quantity:<3} {fmt(line.total):>9}")
    print(f"  {'Subtotal':<33}{fmt(cart.subtotal):>9}")
    print(f"  {'Tax':<33}{fmt(cart.tax):>9}")
    print(f"  {'TOTAL':<33}{fmt(cart.total):>9}")


def checkout(cart: Cart) -> None:
    if cart.is_empty():
        print("Nothing to pay for.")
        return
    print(f"Total due: {fmt(cart.total)}")
    try:
        payment = pay_cash(cart.total, input("Cash given: $").strip())
    except PaymentError as e:
        print(f"Payment failed: {e}")
        return
    except InvalidOperation:
        print("Payment failed: enter a number")
        return

    print(f"Change: {fmt(payment.change)}")
    if payment.change_breakdown:
        coins = ", ".join(f"{n} x {name}" for name, n in payment.change_breakdown)
        print(f"Give back: {coins}")
    print("Sale complete. Thank you!\n")
    cart.clear()


def handle(command: str, cart: Cart, catalog: Catalog) -> bool:
    """Run one command. Returns False when the user wants to quit."""
    parts = command.split()
    if not parts:
        return True
    word, args = parts[0].lower(), parts[1:]

    try:
        if word in ("quit", "exit", "q"):
            return False
        elif word == "help":
            print(HELP)
        elif word == "list":
            for p in catalog.all_products():
                tag = "" if p.taxable else "  (no tax)"
                print(f"  {p.sku:<6} {p.name:<22} {fmt(p.price):>8}{tag}")
        elif word == "find":
            text = " ".join(args)
            matches = catalog.search(text)
            for p in matches:
                tag = "" if p.taxable else "  (no tax)"
                print(f"  {p.sku:<6} {p.name:<22} {fmt(p.price):>8}{tag}")
            if not matches:
                print("No matches.")
        elif word == "remove":
            cart.remove(args[0], int(args[1]) if len(args) > 1 else None)
            show_cart(cart)
        elif word == "cart":
            show_cart(cart)
        elif word == "pay":
            checkout(cart)
        else:
            # Anything else is treated as an item code to scan.
            product = catalog.get(word)
            qty = int(args[0]) if args else 1
            cart.add(product, qty)
            print(f"Added {qty} x {product.name} ({fmt(product.price)} each)")
    except IndexError:
        print("That command needs more information. Type 'help'.")
    except (KeyError, ValueError) as e:
        print(f"Error: {e.args[0] if e.args else 'invalid input'}")
    return True


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Terminal cashier / point-of-sale program")
    parser.add_argument("--catalog", default=DEFAULT_CATALOG, help="product CSV file")
    parser.add_argument("--tax", default="6.625", help="sales tax percent (default 6.625, New Jersey)")
    args = parser.parse_args(argv)

    catalog = Catalog.from_csv(args.catalog)
    cart = Cart(tax_rate=Decimal(args.tax) / 100)

    print("=== Cashier ===  (type 'help' for commands)")
    while True:
        try:
            command = input("> ")
        except EOFError:
            break
        if not handle(command, cart, catalog):
            break
    print("Goodbye!")
