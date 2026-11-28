# How the system works (the story)

Global Paints sells paint. Here is one order from start to finish, with numbers.

1. ORDER      We ask a supplier for 1000 tins of Sunshine White.
              -> a Requisition (Draft, then Submitted, then Approved) with one RequisitionItem.
2. ARRIVE     The truck brings 950 tins.
              -> a StockArrival: expected 1000, received 950, so 50 are MISSING.
3. CHECK      We check the tins and find 100 damaged.
              -> 100 go to DamagedStock (set aside).
              -> 850 go to StockIn, and Storage goes up by 850.
              (850 good + 100 damaged = 950 received)
4. SELL       A customer buys 200 tins.
              -> a Sale. Storage goes down by 200. We earn money.
5. TRANSFER   We send 300 tins to our Kireka branch.
              -> a BranchTransfer. Storage goes down by 300. No money (it is not a sale).
              Kireka's stock is not tracked by us.
6. DELIVER    A driver takes the sale in a vehicle.
              -> a Delivery. We check the driver's permit and the vehicle's insurance first.
7. NOW        Storage has 850 - 200 - 300 = 350 tins left.

## Who talks to whom
    main.py              tells the story, by calling the services
    *_service.py files   do the steps (they use the classes)
    the other classes    keep their own data safe and refuse bad values

Rule: classes never call services. Only main.py prints.

## The one inheritance
    StockOut  (parent: what ALL stock leaving has in common)
       |-- Sale            (has a customer and prices, counts as money)
       |-- BranchTransfer  (goes to Kireka, no money)
Both children have process() and get_total_value(), but each does them differently.
That is polymorphism: we can put a Sale and a BranchTransfer in one list and call process() on each.
