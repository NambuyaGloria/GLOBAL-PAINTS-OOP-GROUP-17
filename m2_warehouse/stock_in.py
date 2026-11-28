"""
StockIn          OWNER: Member 2          BUILD ROUND: 4

WHAT IT IS:
    Good tins from an arrival that are added to storage.

WHAT TO STORE (attributes, make them private):
    stock_in_id    - unique number
    arrival        - the StockArrival it came from
    quantity       - how many good tins
    authorized_by  - who approved it
    date_stocked   - the date
    product        - taken from the arrival, not typed in

WHAT IT MUST DO (methods):
    get_details()               - return the info as text
    validate_against_arrival()  - check product and quantity match the arrival

RULES (raise an error if broken):
    - quantity must be more than 0
    - the product is always the arrival's product
    - only good tins go here, never damaged ones

USES: StockArrival
USED BY: InventoryService
WRITE TESTS IN: m2_warehouse/test_warehouse.py
"""


class StockIn:

    def __init__(self, stock_in_id, arrival, quantity, authorized_by, date_stocked):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_details(self):
        # TODO: return the info as text
        pass

    def validate_against_arrival(self):
        # TODO: check product and quantity match the arrival
        pass
