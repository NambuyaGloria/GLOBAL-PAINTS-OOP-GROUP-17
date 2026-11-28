# Member 2: Warehouse (receiving and checking paint)

## Your job
You handle ARRIVALS. When paint arrives you record it, check for damage, send the good tins to storage and set the damaged ones aside.

## Your files (build in this order)
| Order | File | What it is | Needs first |
|---|---|---|---|
| 1 | stock_arrival.py | A shipment that arrived | RequisitionItem (Member 1) |
| 2 | stock_in.py | Good tins added to storage | StockArrival |
| 3 | damaged_stock.py | Damaged tins set aside | StockArrival |
| 4 | inventory_service.py | The manager: receive, check, post to storage, release stock | Storage and Product (Member 3), Requisition (Member 1), your classes |
| 5 | test_warehouse.py | Your tests | your classes |

## You need from others
- Product and Storage from Member 3
- Requisition and RequisitionItem from Member 1

If something you need is not ready yet, code against the names in that file's header (the header already lists the
attributes and methods). You can write your class now and test it once theirs is ready.

## Others need from you
- Members 4 and 5 need your InventoryService (release_items) to take stock out

## How to work
1. Open the first file in the table. The top of the file tells you what to store, what methods to write and the rules.
2. Replace each `# TODO` with code. Copy the pattern in ../docs/CODING_PATTERN.md.
3. Open your test file, write the tests for that class, delete the `skipTest` line, and run them.
4. Commit your files to git (small commits, only your own folder). Then do the next file.

## Run your tests (from the Global_Paints_System folder)
    python -m unittest discover -s m2_warehouse -t . -p "test_*.py"

## You are done when
- [ ] every file in your table is written
- [ ] every rule in each file header is checked in the code
- [ ] your tests are written and pass (no skipTest left)
- [ ] your files are committed

## In the presentation you explain
Data integrity: good + damaged = received, checking only once, and the shortage is calculated, not stored.
