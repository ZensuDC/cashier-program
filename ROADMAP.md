# Roadmap

Each step is small enough to finish in one sitting (about 30 to 60 minutes).
Do one step, make sure the tests pass, then commit and push it. Several small
commits spread over different days is what fills in your GitHub graph, and it
also shows employers how you work.

## Your routine for every step

1. Write the code for the step.
2. Run the tests in the VS Code terminal: `python -m pytest`
3. Try it by hand: `python -m cashier`
4. In VS Code, open **Source Control** (the branch icon on the left), type a
   short message like `Add percent discount`, and click **Commit**.
5. Click **Sync Changes** to push it to GitHub.

Tip: add a test for every feature. A project with real tests stands out on a resume.

## Done

- [x] Product catalog loaded from CSV
- [x] Cart with add, remove, and quantities
- [x] Sales tax on taxable items only
- [x] Cash payments with change in bills and coins
- [x] Tests for all of the above

## Next steps

### Easy
- [x] **Search products.** Add a `find <text>` command. Hint: `Catalog.search()` already exists; call it from `handle()` in `cli.py`.
- [x] **Void a sale.** Add a `void` command that empties the cart. Hint: `cart.clear()`.
- [x] **More products.** Add 10 more rows to `data/catalog.csv`, including a few tax-free ones.
- [ ] **Card payments.** Add a `pay_card(total)` function in `payment.py` that charges the exact total with no change, and ask "cash or card?" in `checkout()`.

### Medium
- [ ] **Percent discount.** Add `cart.apply_percent_discount(10)` and a `discount 10` command. Reject numbers below 0 or above 100. Decide: is tax charged before or after the discount? (Most stores: after.)
- [ ] **Coupons.** Add `coupon 2.50` for dollars off. Make sure the total can never go below $0.00.
- [ ] **Printed receipt.** Create `receipt.py` with a function that returns the receipt as a string: store name, date, each item, subtotal, tax, total, cash given, change. Keep every line 40 characters wide like a real receipt printer.
- [ ] **Save receipts.** Write each receipt to a `receipts/` folder as a `.txt` file named after the sale time.

### Harder
- [ ] **Sales history in a database.** Create `storage.py` using Python's built-in `sqlite3` module. Save each sale and its items. Test it with `SalesStore(":memory:")` so the tests don't create files.
- [ ] **Daily report.** Add a `report` command: number of sales, total revenue, total tax, and the 5 best-selling items. This is a good chance to practice SQL `GROUP BY`.
- [ ] **Inventory.** Add a stock count to each product. Selling an item lowers it, and you can't sell more than you have. Warn when stock is below 5.
- [ ] **Refunds.** Add `refund <sale number>` that looks up a past sale, puts items back in stock, and records the refund.
- [ ] **Export to CSV.** Add `export` to write the day's sales to a CSV file that opens in Excel.

### Stretch
- [ ] **Desktop window.** Build a simple window with `tkinter` (built into Python): a product list, a cart, and a Pay button. Reuse the same `Cart` and `Catalog` classes; only the screen part is new.
- [ ] **GitHub Actions.** Add a workflow file that runs your tests automatically on every push, and put the green "tests passing" badge at the top of this README.

When you finish a step, change its `[ ]` to `[x]` in this file as part of the same commit.
