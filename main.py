"""
main.py          OWNER: Member 5          BUILD LAST

WHAT IT IS:
    The story we run in the presentation: order paint, receive it, check it, store it,
    sell some, send some to Kireka, deliver. It only CALLS the services. No rules here.

RUN IT:  python main.py     (from the global_paints folder)

IMPORT WHAT YOU NEED, for example:
    from m3_storage import Product
    from m1_procurement import ProcurementService
    from m2_warehouse import InventoryService
    from m5_distribution import Customer, DistributionService
    from m6_fleet import Vehicle, Driver, FleetService
"""


def main():
    # 1. Make the 4 services. Make a supplier, 2 products, a customer, a vehicle and a driver.
    # 2. Make a requisition with items. Submit it, approve it.
    # 3. Record an arrival: 1000 expected, 950 received.
    # 4. Check it: 100 damaged. Print: 850 good, 100 damaged, 50 missing.
    # 5. Make ONE sale (200 tins) and ONE transfer to Kireka (300 tins).
    # 6. Put both in one list and process them with one call. Print each value (sale has money, transfer shows 0).
    # 7. Deliver the sale: schedule, start, complete.
    # 8. Print the stock left and the total revenue. Then try to sell too much and print the error.
    pass


if __name__ == "__main__":
    main()
