"""
StockArrival          OWNER: Member 2          BUILD ROUND: 3

WHAT IT IS:
    Paint that arrived from the supplier, and what we found when we checked it.

WHAT TO STORE (attributes, make them private):
    arrival_id         - unique number
    requisition_item   - what was ordered
    quantity_expected  - how many we expected in this shipment
    quantity_received  - how many really came
    received_by        - who received it
    brought_by         - who brought it
    date_delivered     - the date
    remarks            - notes (optional)
    inspection_status  - Pending / Good condition / Partially damaged / Fully damaged / No goods received

WHAT IT MUST DO (methods):
    get_shortage()                 - expected minus received, never below 0
    set_inspection_status(status)  - set after checking, ONCE only
    get_accepted_quantity()        - total good tins (from StockIn records)
    get_damaged_quantity()         - total damaged tins (from DamagedStock records)
    is_balanced()                  - True if accepted + damaged = received

RULES (raise an error if broken):
    - received cannot be more than expected
    - expected cannot be more than what was ordered
    - an arrival can only be checked once
    - do NOT store the shortage, calculate it
    - example: 1000 expected, 950 received, 100 damaged -> 850 good, 100 damaged, 50 missing

USES: RequisitionItem
USED BY: StockIn, DamagedStock, InventoryService
WRITE TESTS IN: m2_warehouse/test_warehouse.py
"""


class StockArrival:

    def __init__(self, arrival_id, requisition_item, quantity_expected, quantity_received, received_by, brought_by, date_delivered, remarks):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_shortage(self):
        # TODO: expected minus received, never below 0
        pass

    def set_inspection_status(self, status):
        # TODO: set after checking, ONCE only
        pass

    def get_accepted_quantity(self):
        # TODO: total good tins (from StockIn records)
        pass

    def get_damaged_quantity(self):
        # TODO: total damaged tins (from DamagedStock records)
        pass

    def is_balanced(self):
        # TODO: True if accepted + damaged = received
        pass
