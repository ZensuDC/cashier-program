# Cashier (Point-of-Sale) Program

A terminal cashier program written in Python. It rings up items from a product
catalog, adds New Jersey sales tax (6.625%), takes cash, and works out the exact bills and coins to
give back as change.

This project is being built step by step. See [ROADMAP.md](ROADMAP.md) for
what's done and what's coming next.

## Features

- **Product catalog** loaded from a CSV file (`data/catalog.csv`)
- **Cart** that combines repeat scans, and lets you remove some or all of an item
- **NJ sales tax** (6.625%) applied only to taxable items (groceries like milk and bread are tax-free in NJ)
- **Cash payments** with change broken into the fewest bills and coins
- **Exact money math** using `Decimal` instead of `float`, so $0.10 + $0.20 is really $0.30
- **Automated tests** with `pytest`

## Running it

Requires Python 3.10 or newer. No extra packages are needed to run it.

```bash
python -m cashier
```

```
=== Cashier ===  (type 'help' for commands)
> A100 3
Added 3 x Apple ($0.79 each)
> D400
Added 1 x Coffee (12 oz) ($8.49 each)
> pay
Total due: $11.42
Cash given: $20
Change: $8.58
Give back: 1 x $5 bill, 3 x $1 bill, 2 x quarter, 1 x nickel, 3 x penny
Sale complete. Thank you!
```

Options: `--tax 7` sets a different tax percent, `--catalog my_items.csv` uses your own product list.

## Running the tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## How the code is organized

| File | Responsibility |
|---|---|
| `cashier/money.py` | Rounding to the cent and formatting dollars |
| `cashier/catalog.py` | `Product` and `Catalog` classes, CSV loading |
| `cashier/cart.py` | `Cart`: line items, tax, totals |
| `cashier/payment.py` | Cash payments and change-making |
| `cashier/cli.py` | The interactive menu (the only file that uses `input`/`print`) |

The business logic never talks to the keyboard or screen, which is what makes it easy to test.

## License

MIT. See [LICENSE](LICENSE).
