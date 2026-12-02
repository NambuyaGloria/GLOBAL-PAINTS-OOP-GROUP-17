# Group submission

- Group number / catch-up label: Group 17
- Project: Global Paints Uganda, Namanve: Stock Control System (CSC2105 Object Oriented Programming)
- Group repository URL: https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17
- Final branch: `main`
- Deadline: TO FILL

## Members and milestone work

| Full name | Access number | Registration number | GitHub username | Milestone / files | Personal branch | Commit link(s) | Merged PR |
|---|---|---|---|---|---|---|---|
| Mwebaza Sheebah Rwanyaga | B34607 | S25B13/017 | SheebahMwebaza | M1: `m1_procurement.py` (Supplier, RequisitionItem, Requisition, ProcurementService) | [Sheebah](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Sheebah) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Sheebah/) | TO FILL (branch not merged into `main` yet) |
| Iyamumpaye Brenda | B33237 | M25B13/030 | IyamumpayeBrenda | M2: `m2_warehouse.py` (StockArrival, StockIn, DamagedStock, InventoryService) | [Brenda](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Brenda) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Brenda/) | [PR 2](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/2), [PR 7](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/7) |
| Wagonda Francis Precious | B33245 | M25B13/038 | franciswagonda | M3: `m3_storage.py` (Product, Role, Storage, User), `roles.py` | [Francis](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Francis) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Francis/) | [PR 1](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/1) (later commits on the branch are not merged yet) |
| Nambuya Gloria | B40321 | S26B13/102 | NambuyaGloria | M4: `m4_stockout.py` (StockOutItem, StockOut, Sale, BranchTransfer) | [Gloria](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Gloria) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Gloria/) | [PR 3](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/3), [PR 9](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/9) |
| Omara Chrispus Adrian | B33146 | M25B13/056 | omara-chrispus-adrian | M5: `m5_distribution.py` (Customer, DistributionService), `main.py`, `persistence.py` | [Adrian](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Adrian) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Adrian/) | [PR 8](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/8) |
| Bukenya Elijah Kirabo | B33770 | M25B13/057 | TO FILL | M6: `m6_fleet.py` (Vehicle, Driver, Delivery, FleetService) | [Elijah-001](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Elijah-001) (also [Elijah](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Elijah)) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Elijah-001/) | [PR 4](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/4), [PR 6](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/6) |

## Branch links

| Branch | Link | Owner |
|---|---|---|
| `main` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/main | Final submission branch |
| `Sheebah` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Sheebah | Mwebaza Sheebah Rwanyaga |
| `Brenda` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Brenda | Iyamumpaye Brenda |
| `Francis` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Francis | Wagonda Francis Precious |
| `Gloria` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Gloria | Nambuya Gloria |
| `Adrian` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Adrian | Omara Chrispus Adrian |
| `Elijah-001` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Elijah-001 | Bukenya Elijah Kirabo |
| `Elijah` | https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Elijah | Bukenya Elijah Kirabo (first branch, already merged) |

## The five milestones

| Milestone | What it covers | Where | Presenter |
|---|---|---|---|
| M1: Object-oriented design and UML | 22 classes, inheritance, association, composition, multiplicity | UML class diagram, `m1_procurement.py` | Sheebah |
| M2: Encapsulation and abstraction | Private attributes, read-only properties, validation, hidden steps such as `inspect_and_post` | `m2_warehouse.py`, `m3_storage.py` | Brenda, Francis |
| M3: Inheritance and reusability | `StockOut` (abstract) with `Sale` and `BranchTransfer`, and the design risk (fragile base class) and how we avoided it | `m4_stockout.py` | Gloria |
| M4: Polymorphism | One loop (`process_all`) handles sales and transfers with no `isinstance` | `m5_distribution.py` | Adrian |
| M5: Testing, data integrity, presentation | Unit tests, custom errors, state rules, live demo | `tests/`, `m6_fleet.py`, `main.py` | Elijah |

## Explain the work

**M1: design.** The system follows paint from order to delivery. A Requisition is approved, stock arrives, is inspected, is stored, is sold or transferred, and is delivered. Requisition owns its RequisitionItems and StockOut owns its StockOutItems (composition). Delivery is linked to a StockOut, a Vehicle and a Driver (association).

**M2: encapsulation and abstraction.** Data is private (`__name`) and read through properties. `Storage.quantity_available` has no setter, so stock can only change through `add_stock` and `remove_stock`. Constructors validate input and raise `ValidationError`. `inspect_and_post` hides the check, decide and change steps behind one call.

**M3: inheritance.** `StockOut` is an abstract class with `process`, `get_total_value` and `describe`. `Sale` and `BranchTransfer` extend it and call `super().__init__`. Design risk: a fragile base class, where a change in the parent breaks the children. We avoided it by keeping parent data private, giving children only small protected helpers, using one level of inheritance and using composition for items.

**M4: polymorphism.** `DistributionService.process_all` loops over a list of stock-outs and calls `process()` on each. A Sale earns money and a BranchTransfer does not, and the loop does not need to know which is which.

**M5: testing and data integrity.** Tests cover normal, boundary and refused cases. Custom errors (`ValidationError`, `IllegalStateError`, `InsufficientStockError`) stop bad actions such as overselling. State rules stop actions out of order, for example a Draft requisition cannot be received.

## Run the final project

From the repository folder (use `python` or `python3`, or `py -3` on Windows):

- Run the system: `python main.py`
- Run the demo story: `python main.py demo`
- Automated checks: `python -m unittest discover -s tests -t .`

Result on final `main`: TO FILL (number of tests run, and OK or failures). When checked, `main` ran 79 tests, OK, with 62 skipped.

## Group evaluation (maximum 250 words)

TO FILL. Suggested points: what each member built, the OOP ideas used (encapsulation, abstraction, inheritance, polymorphism, composition, custom exceptions), what worked well (one file per member, tests, a story with real numbers), and what was hard (merging six branches, matching the code to the UML).

## Final check

- [ ] All six modules work on `main`.
- [ ] Every member has a merged PR.
- [ ] `Sheebah` and `Francis` branches are merged into `main`.
- [ ] Tests are not skipped on final `main`.
- [ ] The UML class diagram and the slides are submitted on Moodle.
- [ ] All members are listed with full names, access numbers, registration numbers and GitHub usernames.
- [ ] Every member can explain their own work.
