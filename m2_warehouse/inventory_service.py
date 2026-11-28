"""
InventoryService          OWNER: Member 2          BUILD ROUND: 5

WHAT IT IS:
    The manager for products, receiving paint, checking it, and the stock we hold.

WHAT IT KEEPS:
    - a dictionary of products
    - a Storage for each product
    - lists of arrivals, StockIn records and DamagedStock records

WHAT IT MUST DO (methods):
    register_product(product)                                                          - store a product and make its Storage (starts at 0)
    record_arrival(requisition, product, expected, received, received_by, brought_by)  - make a StockArrival
    inspect_and_post(arrival, damaged_quantity, description, authorized_by)            - split into damaged and good, add the good to Storage, set the inspection status
    release_items(items)                                                               - take stock out for a StockOut
    get_available(product)                                                             - how many we have
    stock_report()                                                                     - stock of every product

RULES:
    - product codes must be unique
    - goods can only be received for an APPROVED requisition
    - an arrival is checked ONCE (no double posting)
    - good + damaged must equal received
    - release is all or nothing: if one line is short, take nothing
    - do all the checks FIRST, then change anything
    - inspection status: received 0 -> No goods received; none damaged -> Good condition; all damaged -> Fully damaged; otherwise Partially damaged

WRITE TESTS IN: m2_warehouse/test_warehouse.py
"""


class InventoryService:

    def __init__(self):
        # TODO: create the empty dictionaries / lists listed above.
        pass

    def register_product(self, product):
        # TODO: store a product and make its Storage (starts at 0)
        pass

    def record_arrival(self, requisition, product, expected, received, received_by, brought_by):
        # TODO: make a StockArrival
        pass

    def inspect_and_post(self, arrival, damaged_quantity, description, authorized_by):
        # TODO: split into damaged and good, add the good to Storage, set the inspection status
        pass

    def release_items(self, items):
        # TODO: take stock out for a StockOut
        pass

    def get_available(self, product):
        # TODO: how many we have
        pass

    def stock_report(self):
        # TODO: stock of every product
        pass
