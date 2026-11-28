# Member 4: Stock-out (Sale and BranchTransfer)

## Your job
You handle paint LEAVING Namanve. You build the parent class StockOut and its two children, Sale and BranchTransfer. This is the inheritance and polymorphism part.

## Your files (build in this order)
| Order | File | What it is | Needs first |
|---|---|---|---|
| 1 | stock_out_item.py | One line of paint going out | Product (Member 3) |
| 2 | stock_out.py | The PARENT class (abstract) | StockOutItem |
| 3 | sale.py | A sale to a customer (child) | StockOut, Customer (Member 5) |
| 4 | branch_transfer.py | A transfer to Kireka (child) | StockOut |
| 5 | test_stockout.py | Your tests | your classes |

## You need from others
- Product from Member 3
- Customer from Member 5 (a small class, built in round 1)
- InventoryService from Member 2 (only to test process())

If something you need is not ready yet, code against the names in that file's header (the header already lists the
attributes and methods). You can write your class now and test it once theirs is ready.

## Others need from you
- Member 5 needs your Sale and BranchTransfer for the service
- Member 6 needs StockOut for Delivery

## How to work
1. Open the first file in the table. The top of the file tells you what to store, what methods to write and the rules.
2. Replace each `# TODO` with code. Copy the pattern in ../docs/CODING_PATTERN.md.
3. Open your test file, write the tests for that class, delete the `skipTest` line, and run them.
4. Commit your files to git (small commits, only your own folder). Then do the next file.

## Run your tests (from the Global_Paints_System folder)
    python -m unittest discover -s m4_stockout -t . -p "test_*.py"

## You are done when
- [ ] every file in your table is written
- [ ] every rule in each file header is checked in the code
- [ ] your tests are written and pass (no skipTest left)
- [ ] your files are committed

## In the presentation you explain
Abstraction, inheritance and polymorphism: StockOut is the parent, Sale and BranchTransfer are children that do process() and get_total_value() differently. Also one risk of inheritance and how we avoided it (one shallow level).
