# Global Paints System: START HERE

## 1. What are we building?
A system for Global Paints (Namanve). It follows paint from ORDER, to ARRIVAL, to CHECKING for damage,
to STORAGE, to SELLING or SENDING to Kireka, to DELIVERY.
Read docs/HOW_IT_WORKS.md first (3 minutes). It explains it with one example.

## 2. Each person has their own folder
| Member | Open this folder | Your job |
|---|---|---|
| 1 | m1_procurement/ | Ordering paint: suppliers and orders |
| 2 | m2_warehouse/ | Receiving paint, checking damage, posting to stock |
| 3 | m3_storage/ | Product, Storage (stock count) and the basics. Build first! |
| 4 | m4_stockout/ | Paint leaving: StockOut, Sale, BranchTransfer |
| 5 | m5_distribution/ | Customers, the sales manager, and the demo (main.py) |
| 6 | m6_fleet/ | Vehicles, drivers and deliveries |

Inside your folder:
- README.md  tells you your job, your files, and what you need from others
- the code files for your part (each one explains itself at the top)
- your test file

Also: `shared/errors.py` (already done, everyone uses it) and `main.py` (Member 5, last).

## 3. Order to build
Some classes use others, so build in rounds. The round is written at the top of each file.

| Round | Build these |
|---|---|
| 1 | Product, Role, Supplier, Customer, Vehicle, Driver  (they use nothing) |
| 2 | User, RequisitionItem, Storage, StockOutItem |
| 3 | Requisition, StockArrival, StockOut |
| 4 | StockIn, DamagedStock, Sale, BranchTransfer, Delivery |
| 5 | The four services (the files ending in _service.py) |
| 6 | main.py and m5_distribution/test_full_flow.py |

## 4. Run (from inside the Global_Paints_System folder)
    python main.py
    python -m unittest discover -p "test_*.py"
