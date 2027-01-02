"""Interactive terminal cashier."""

# the part you see and type into. all the prints and inputs are in this file
import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .cart import Cart
from .catalog import Catalog
from .money import fmt
from .payment import PaymentError, pay_cash
from .payment import pay_card

# finds data/catalog.csv no matter what folder you run it from
DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "data" / "catalog.csv"

HELP = """
Commands:
  <code> [qty]         add an item, e.g.  A100   or   A100 3
  list                 show all products
  find <text>          search for products by name
  remove <code> [qty]  remove an item (all of it if no qty)
  cart                 show the cart
  pay                  take cash payment
  void                 cancel the sale and empty the cart
  help                 show this list
  quit                 exit
"""


# prints the cart with the subtotal, tax and total
def show_cart(cart: Cart) -> None:
    if cart.is_empty():
        print("Cart is empty.")
        return
    # the :<22 and :>9 stuff just lines up the columns
    for line in cart.items:
        print(f"  {line.product.sku:<6} {line.product.name:<22} x{line.quantity:<3} {fmt(line.total):>9}")
    print(f"  {'Subtotal':<33}{fmt(cart.subtotal):>9}")
    print(f"  {'Tax':<33}{fmt(cart.tax):>9}")
    print(f"  {'TOTAL':<33}{fmt(cart.total):>9}")


# the pay command: asks for the cash and shows the change
def checkout(cart: Cart) -> None:
    if cart.is_empty():
        print("Nothing to pay for.")
        return
    print(f"Total due: {fmt(cart.total)}")
    try:
        # not enough cash or not a number? show a message, don't crash
        method = input("Cash or card? ").strip().lower()
        if method == "card":
            payment = pay_card(cart.total, input("Card number: ").strip())
        else:
            payment = pay_cash(cart.total, input("Cash given: $").strip())
    except PaymentError as e:
        print(f"Payment failed: {e}")
        return
    except InvalidOperation:
        print("Payment failed: enter a number")
        return

    print(f"Change: {fmt(payment.change)}")
    if payment.change_breakdown:
        # makes it look like: 1 x $5 bill, 2 x dime
        coins = ", ".join(f"{n} x {name}" for name, n in payment.change_breakdown)
        print(f"Give back: {coins}")
    print("Sale complete. Thank you!\n")
    cart.clear()


# takes what you typed and figures out which command to run
def handle(command: str, cart: Cart, catalog: Catalog) -> bool:
    """Run one command. Returns False when the user wants to quit."""
    parts = command.split()
    if not parts:
        return True
    # "find dish soap" -> word is "find", args is ["dish", "soap"]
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
            # turns ["dish", "soap"] back into "dish soap"
            text = " ".join(args)
            matches = catalog.search(text)
            for p in matches:
                tag = "" if p.taxable else "  (no tax)"
                print(f"  {p.sku:<6} {p.name:<22} {fmt(p.price):>8}{tag}")
            if not matches:
                print("No matches.")
        elif word == "remove":
            # "remove A100 2" takes off 2, "remove A100" takes off all of them
            cart.remove(args[0], int(args[1]) if len(args) > 1 else None)
            show_cart(cart)
        elif word == "cart":
            show_cart(cart)
        elif word == "pay":
            checkout(cart)
        elif word == "void":
            if cart.is_empty():
                print("Nothing to void.")
            else:
                cart.clear()
                print("Sale voided.")
        else:
            # Anything else is treated as an item code to scan.
            product = catalog.get(word)
            # "A100 3" adds 3, just "A100" adds 1
            qty = int(args[0]) if args else 1
            cart.add(product, qty)
            print(f"Added {qty} x {product.name} ({fmt(product.price)} each)")
    except IndexError:
        print("That command needs more information. Type 'help'.")
    except (KeyError, ValueError) as e:
        print(f"Error: {e.args[0] if e.args else 'invalid input'}")
    # True = keep going, False = quit
    return True


# starts everything up: loads the products, makes a cart, asks for commands
def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Terminal cashier / point-of-sale program")
    parser.add_argument("--catalog", default=DEFAULT_CATALOG, help="product CSV file")
    parser.add_argument("--tax", default="6.625", help="sales tax percent (default 6.625, New Jersey)")
    args = parser.parse_args(argv)

    catalog = Catalog.from_csv(args.catalog)
    # 6.625 / 100 = 0.06625
    cart = Cart(tax_rate=Decimal(args.tax) / 100)

    print("=== Cashier ===  (type 'help' for commands)")
    # keep asking for commands until they quit
    while True:
        try:
            command = input("> ")
        except EOFError:
            break
        if not handle(command, cart, catalog):
            break
    print("Goodbye!")
