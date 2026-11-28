# Member 5: Customers, the distribution service and the demo

## Your job
You handle CUSTOMERS and the manager for sales and transfers. You also build main.py, the story we show in the presentation, and the end-to-end test. Do Customer first because Member 4 needs it.

## Your files (build in this order)
| Order | File | What it is | Needs first |
|---|---|---|---|
| 1 | customer.py | A buyer | nothing |
| 2 | distribution_service.py | The manager for sales and transfers | Sale, BranchTransfer (Member 4), InventoryService (Member 2) |
| 3 | test_distribution.py | Tests for Customer and the service | your classes |
| 4 | ../main.py | The story we run (last) | everything |
| 5 | test_full_flow.py | One test of the whole story (last) | everything |

## You need from others
- Sale and BranchTransfer from Member 4
- InventoryService from Member 2
- Everything from everyone for main.py

If something you need is not ready yet, code against the names in that file's header (the header already lists the
attributes and methods). You can write your class now and test it once theirs is ready.

## Others need from you
- Member 4 needs your Customer (build it on day 1)

## How to work
1. Open the first file in the table. The top of the file tells you what to store, what methods to write and the rules.
2. Replace each `# TODO` with code. Copy the pattern in ../docs/CODING_PATTERN.md.
3. Open your test file, write the tests for that class, delete the `skipTest` line, and run them.
4. Commit your files to git (small commits, only your own folder). Then do the next file.

## Run your tests (from the Global_Paints_System folder)
    python -m unittest discover -s m5_distribution -t . -p "test_*.py"

## You are done when
- [ ] every file in your table is written
- [ ] every rule in each file header is checked in the code
- [ ] your tests are written and pass (no skipTest left)
- [ ] your files are committed

## In the presentation you explain
Polymorphism in use: one loop processes a mixed list of sales and transfers with no isinstance checks. Also how all the pieces connect in the demo.
