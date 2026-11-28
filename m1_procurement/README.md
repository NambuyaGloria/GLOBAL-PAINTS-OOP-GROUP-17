# Member 1: Procurement (ordering paint)

## Your job
You handle ORDERING. You build the Supplier, the Requisition (the order) and its lines, and the ProcurementService that manages them.

## Your files (build in this order)
| Order | File | What it is | Needs first |
|---|---|---|---|
| 1 | supplier.py | A company we buy paint from | nothing |
| 2 | requisition_item.py | One line of an order | Product (Member 3) |
| 3 | requisition.py | The order, with its lines and its status | Supplier, RequisitionItem |
| 4 | procurement_service.py | The manager for suppliers and orders | Supplier, Requisition |
| 5 | test_procurement.py | Your tests (write them as you go) | your classes |

## You need from others
- Product from Member 3 (round 1)

If something you need is not ready yet, code against the names in that file's header (the header already lists the
attributes and methods). You can write your class now and test it once theirs is ready.

## Others need from you
- Member 2 needs your Requisition and RequisitionItem to record arrivals

## How to work
1. Open the first file in the table. The top of the file tells you what to store, what methods to write and the rules.
2. Replace each `# TODO` with code. Copy the pattern in ../docs/CODING_PATTERN.md.
3. Open your test file, write the tests for that class, delete the `skipTest` line, and run them.
4. Commit your files to git (small commits, only your own folder). Then do the next file.

## Run your tests (from the Global_Paints_System folder)
    python -m unittest discover -s m1_procurement -t . -p "test_*.py"

## You are done when
- [ ] every file in your table is written
- [ ] every rule in each file header is checked in the code
- [ ] your tests are written and pass (no skipTest left)
- [ ] your files are committed

## In the presentation you explain
Composition: a Requisition owns its lines. Also the allowed status order (Draft, Submitted, Approved).
