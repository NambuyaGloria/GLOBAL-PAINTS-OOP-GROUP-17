# Group submission

- Group number / catch-up label: Group 17
- Project: Global Paints Uganda, Namanve: Stock Control System (CSC2105 Object Oriented Programming)
- Group repository URL: https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17
- Final branch: `main`

## Members and milestone work

| Full name | Access number | Registration number | GitHub username | Milestone / files | Personal branch | Commit link(s) | Merged PR |
|---|---|---|---|---|---|---|---|
| Mwebaza Sheebah Rwanyaga | B34607 | S25B13/017 | SheebahMwebaza | M1: `m1_procurement.py` (Supplier, RequisitionItem, Requisition, ProcurementService) | [Sheebah](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Sheebah) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Sheebah/) | [PR 7](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/7) |
| Iyamumpaye Brenda | B33237 | M25B13/030 | IyamumpayeBrenda | M2: `m2_warehouse.py` (StockArrival, StockIn, DamagedStock, InventoryService) | [Brenda](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Brenda) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Brenda/) | [PR 2](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/2), |
| Wagonda Francis Precious | B33245 | M25B13/038 | franciswagonda | M3: `m3_storage.py` (Product, Role, Storage, User), `roles.py` | [Francis](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Francis) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Francis/) | [PR 1](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/1), [PR 11](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/11) |
| Nambuya Gloria | B40321 | S26B13/102 | NambuyaGloria | M4: `m4_stockout.py` (StockOutItem, StockOut, Sale, BranchTransfer) | [Gloria](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Gloria) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Gloria/) | [PR 3](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/3), [PR 9](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/9) |
| Omara Chrispus Adrian | B33146 | M25B13/056 | omara-chrispus-adrian | M5: `m5_distribution.py` (Customer, DistributionService), `main.py`, `persistence.py` | [Adrian](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Adrian) | [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Adrian/) | [PR 8](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/8) |
| Bukenya Elijah Kirabo | B33770 | M25B13/057 | Bukenya-Elijah-Kirabo | M6: `m6_fleet.py` (Vehicle, Driver, Delivery, FleetService) | [Elijah-001](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/tree/Elijah-001)| [commits](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/commits/Elijah-001/) | [PR 4](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/4), [PR 6](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/6), [PR 12](https://github.com/NambuyaGloria/GLOBAL-PAINTS-OOP-GROUP-17/pull/12) |

## What each member built

**Mwebaza Sheebah Rwanyaga: M1, procurement (`m1_procurement.py`).** She built the start of the story: how paint is ordered.
- `Supplier` keeps the supplier's name, country and contact, and checks them before saving.
- `RequisitionItem` is one product line on an order (product, quantity, unit price) and works out its own line total.
- `Requisition` is the purchase order. It owns its items (composition) and moves through Draft, Submitted, Approved or Cancelled. Each step is allowed only from the right status, for example only a Draft can be submitted.
- `ProcurementService` adds suppliers and creates and finds requisitions.
- OOP ideas: composition, encapsulation, state rules.

**Iyamumpaye Brenda: M2, warehouse (`m2_warehouse.py`).** She built what happens when the paint arrives.
- `StockArrival` records one delivery from a supplier: what was expected, what came, and who received it. It checks that accepted plus damaged adds up to what was received.
- `StockIn` is the good stock that goes into the store. `DamagedStock` is the broken stock, which stays on record until it is resolved.
- `InventoryService` runs the work. `record_arrival` and `inspect_and_post` hide the check, decide and post steps behind single calls. `release_items` takes stock out for all items or none.
- OOP ideas: encapsulation, abstraction (hidden steps), composition.

**Wagonda Francis Precious: M3, storage and users (`m3_storage.py`, `roles.py`).** He built where stock is kept and who may act.
- `Product` holds the product code, name, category and price.
- `Storage` holds the quantity of one product. The quantity has no setter, so it changes only through `add_stock` and `remove_stock`, and it can never go below zero.
- `Role` holds a fixed set of permissions, and `User` has a role and asks it `can(...)` (delegation). `roles.py` lists the roles and what each may do.
- OOP ideas: encapsulation (read-only property, no setter), delegation, association.

**Nambuya Gloria: M4, stock out (`m4_stockout.py`).** She built how stock leaves the store, and the inheritance.
- `StockOutItem` is one line of a stock-out.
- `StockOut` is an abstract class. It owns the items and promises `process`, `get_total_value` and `describe`.
- `Sale` extends it and earns money from a customer. `BranchTransfer` extends it, moves stock to another branch with no money, and has `confirm_receipt`. Both call `super()` and override `add_item` and `process`.
- OOP ideas: abstraction, inheritance, overriding, composition. The design risk (fragile base class) is covered here.

**Omara Chrispus Adrian: M5, distribution and the program (`m5_distribution.py`, `main.py`, `persistence.py`).** He built the part that ties the classes together.
- `Customer` holds the customer's details.
- `DistributionService` creates sales and transfers. `process_all` loops over a mixed list and calls `process()` on each with no `isinstance`, which is the polymorphism.
- `main.py` is the menu and the `App`. It hides actions the role may not do and checks the permission again before running one (two locks). `python main.py demo` runs the whole story.
- `persistence.py` saves and loads the data (SQLite and pickle) and rolls back if something fails.
- OOP ideas: polymorphism, layered design, security by role.

**Bukenya Elijah Kirabo: M6, fleet and delivery (`m6_fleet.py`).** He built how paint reaches the customer.
- `Vehicle` and `Driver` keep status, insurance and permit dates, and say whether they are available.
- `Delivery` links one stock-out, one vehicle and one driver (association). It moves through Scheduled, In transit, Completed, Cancelled or Failed.
- `FleetService` checks the vehicle and driver documents, schedules deliveries, and starts, completes, cancels or fails them.
- OOP ideas: association, state rules, validation of dates and documents.

**Together.** All six files are linked by one story: an order is approved (M1), stock arrives and is inspected (M2), it is stored (M3), then sold or transferred (M4, M5), and finally delivered (M6). `main.py` and the 147 tests in `tests/` check that the whole flow works.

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

**M5: testing and data integrity.** Tests cover normal, boundary and refused cases, and the corrections made after review (see below). Custom errors (`ValidationError`, `IllegalStateError`, `InsufficientStockError`, `PermissionDeniedError`) stop bad actions such as overselling or a user doing something their role does not allow. State rules stop actions out of order, for example a Draft requisition cannot be received.

## Run the final project

From the repository folder (use `python` or `python3`, or `py -3` on Windows):

- Run the system: `python main.py`
- Run the demo story: `python main.py demo`
- Automated checks: `python -m unittest discover -s tests -t .`

Result on final `main`: 147 tests run, OK, none skipped (confirm this again on `main` after the last merge and write the result here). The demo ends with stock 350 and three forbidden actions refused.

## Corrections after review

After the review we fixed the points below. Each one has a test in `tests/test_corrections.py`.

- Receiving: the total received can never go above the quantity ordered, even across several deliveries.
- Duplicates: two drivers or two vehicles cannot have the same id, and a vehicle cannot have the same permit twice.
- Stock: a reserved status was added, and a stock-out can have only one active delivery at a time.
- Cancel: a delivery can be cancelled and the stock is released correctly.
- Errors: `PermissionDeniedError` was added to `errors.py` (the menu and `main.py` use it).
- Merge fix: `Sheebah` (the finished `m1_procurement.py`) is merged into `main`, and the `tests/` folder is restored.
- Known limit: vehicle carrying capacity is documented but not enforced.
