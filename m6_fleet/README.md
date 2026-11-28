# Member 6: Fleet (vehicles, drivers, deliveries)

## Your job
You handle DELIVERY. You build Vehicle, Driver and Delivery, and the FleetService that checks the driver's permit and the vehicle's insurance before a delivery.

## Your files (build in this order)
| Order | File | What it is | Needs first |
|---|---|---|---|
| 1 | vehicle.py | A vehicle | nothing |
| 2 | driver.py | A driver and permit | nothing |
| 3 | delivery.py | One delivery, with status steps | StockOut (Member 4), Vehicle, Driver |
| 4 | fleet_service.py | The manager for vehicles, drivers, deliveries | Vehicle, Driver, Delivery |
| 5 | test_fleet.py | Your tests | your classes |

## You need from others
- StockOut (and Sale) from Member 4 for Delivery

If something you need is not ready yet, code against the names in that file's header (the header already lists the
attributes and methods). You can write your class now and test it once theirs is ready.

## Others need from you
- Member 5 needs your FleetService for main.py

## How to work
1. Open the first file in the table. The top of the file tells you what to store, what methods to write and the rules.
2. Replace each `# TODO` with code. Copy the pattern in ../docs/CODING_PATTERN.md.
3. Open your test file, write the tests for that class, delete the `skipTest` line, and run them.
4. Commit your files to git (small commits, only your own folder). Then do the next file.

## Run your tests (from the Global_Paints_System folder)
    python -m unittest discover -s m6_fleet -t . -p "test_*.py"

## You are done when
- [ ] every file in your table is written
- [ ] every rule in each file header is checked in the code
- [ ] your tests are written and pass (no skipTest left)
- [ ] your files are committed

## In the presentation you explain
Association: a Delivery links one StockOut, one Vehicle and one Driver. Also the checks (expired permit or insurance) and the status steps.
