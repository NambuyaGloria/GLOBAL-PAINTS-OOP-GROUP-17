# Member 3: Storage, Product and the basics

## Your job
You build the BASIC blocks everyone uses: Product, Role, User and Storage (the stock count). The shared errors are already done in the shared folder. Build Product and Storage FIRST, because many people wait for them.

## Your files (build in this order)
| Order | File | What it is | Needs first |
|---|---|---|---|
| 1 | product.py | One type of paint | nothing |
| 2 | role.py | A staff job title | nothing |
| 3 | storage.py | The stock count of one product | Product |
| 4 | user.py | A staff member (optional) | Role |
| 5 | test_storage.py | Your tests | your classes |

## You need from others
- nothing

If something you need is not ready yet, code against the names in that file's header (the header already lists the
attributes and methods). You can write your class now and test it once theirs is ready.

## Others need from you
- Everyone needs Product. Members 1, 2, 4, 5 and 6 depend on you in the first days.

## How to work
1. Open the first file in the table. The top of the file tells you what to store, what methods to write and the rules.
2. Replace each `# TODO` with code. Copy the pattern in ../docs/CODING_PATTERN.md.
3. Open your test file, write the tests for that class, delete the `skipTest` line, and run them.
4. Commit your files to git (small commits, only your own folder). Then do the next file.

## Run your tests (from the Global_Paints_System folder)
    python -m unittest discover -s m3_storage -t . -p "test_*.py"

## You are done when
- [ ] every file in your table is written
- [ ] every rule in each file header is checked in the code
- [ ] your tests are written and pass (no skipTest left)
- [ ] your files are committed

## In the presentation you explain
Encapsulation: the stock quantity is private and can only change through add_stock and remove_stock, and it can never go below zero.
