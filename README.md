# Global Paints System: START HERE

## 1. What are we building?
A system for Global Paints (Namanve). It follows paint from ORDER, to ARRIVAL, to CHECKING for damage,
to STORAGE, to SELLING or SENDING to Kireka, to DELIVERY.

## 2. The story (one example with numbers)
1. ORDER      We ask a supplier for 1000 tins.            -> Requisition (Draft, Submitted, Approved)
2. ARRIVE     The truck brings 950 tins.                  -> StockArrival: 50 are MISSING
3. CHECK      100 tins are damaged.                       -> 100 go to DamagedStock, 850 go to StockIn and Storage +850
4. SELL       A customer buys 200 tins.                   -> Sale. Storage -200. We earn money.
5. TRANSFER   We send 300 tins to our Kireka branch.      -> BranchTransfer. Storage -300. No money (not a sale).
6. DELIVER    A driver takes the sale in a vehicle.       -> Delivery (we check permit and insurance first)
7. NOW        850 - 200 - 300 = 350 tins left in Storage.

The one inheritance:   StockOut (parent)  ->  Sale  and  BranchTransfer  (children)
Both children have process() and get_total_value() but each does them differently. That is polymorphism.

## 3. Files and who owns them
    global_paints/
    +-- README.md              this file
    +-- errors.py              the 3 shared errors (already done)
    +-- main.py                the demo story (Member 5, last)
    +-- m1_procurement.py      MEMBER 1:  Supplier, RequisitionItem, Requisition, ProcurementService
    +-- m2_warehouse.py        MEMBER 2:  StockArrival, StockIn, DamagedStock, InventoryService
    +-- m3_storage.py          MEMBER 3:  Product, Role, Storage, User     (ALREADY FINISHED)
    +-- m4_stockout.py         MEMBER 4:  StockOutItem, StockOut, Sale, BranchTransfer
    +-- m5_distribution.py     MEMBER 5:  Customer, DistributionService
    +-- m6_fleet.py            MEMBER 6:  Vehicle, Driver, Delivery, FleetService
    +-- tests/                 test_m1.py ... test_m6.py (one per member) and test_full_flow.py

You edit ONLY your own file and your own test file. That way git never has conflicts.

## 4. How to work (4 steps)
1. Open YOUR file. The top tells you your job, what you need from others, and what others need from you.
2. Go to the first class. Read its sections: WHAT IT IS, EXPECTED BEHAVIOUR, STEPS, DONE WHEN. Follow the STEPS and replace each `# TODO` with code (copy the pattern in section 6).
3. Write that class's tests in your test file and run them.
4. Commit. Then do the next class.

## 5. Order to build
| Round | Build these |
|---|---|
| 1 | Product (done), Role (done), Supplier, Customer, Vehicle, Driver |
| 2 | Storage (done), User (done), RequisitionItem, StockOutItem |
| 3 | Requisition, StockArrival, StockOut |
| 4 | StockIn, DamagedStock, Sale, BranchTransfer, Delivery |
| 5 | The four services (ProcurementService, InventoryService, DistributionService, FleetService) |
| 6 | main.py and tests/test_full_flow.py |

Member 3's file is finished, so everyone can use Product and Storage right now.
If a class you need is not ready, write yours from the notes in its section and test it later.

## 6. The pattern to copy
    from errors import ValidationError, IllegalStateError

    class Example:
        def __init__(self, name, price):
            if name.strip() == "":
                raise ValidationError("Name cannot be empty")     # check first
            if price < 0:
                raise ValidationError("Price cannot be negative")
            self.__name = name                                    # two underscores = private
            self.__price = price
            self.__status = "Draft"

        @property
        def name(self):                                           # others can READ it
            return self.__name

        def submit(self):                                         # change status only in allowed steps
            if self.__status != "Draft":
                raise IllegalStateError("Only a Draft can be submitted")
            self.__status = "Submitted"

Remember: check before you store. Things you can calculate (shortage, line total) are methods, not stored.
Never print inside a class. Only main.py prints.

## 7. Run (from inside the global_paints folder)
    python main.py
    python -m unittest discover -s tests -t .
