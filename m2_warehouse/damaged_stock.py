"""
DamagedStock          OWNER: Member 2          BUILD ROUND: 4

WHAT IT IS:
    Damaged tins from an arrival that are set aside.

WHAT TO STORE (attributes, make them private):
    damage_id           - unique number
    arrival             - the StockArrival it came from
    quantity_damaged    - how many damaged tins
    damage_description  - what is wrong
    date_recorded       - the date
    resolution_status   - Pending -> Returned to supplier / Written off / Reworked

WHAT IT MUST DO (methods):
    resolve(resolution)  - choose what happened to the tins
    get_details()        - return the info as text

RULES (raise an error if broken):
    - quantity must be more than 0
    - description cannot be empty
    - starts as Pending and can be resolved ONCE only
    - damaged tins never go into storage

USES: StockArrival
USED BY: InventoryService
WRITE TESTS IN: m2_warehouse/test_warehouse.py
"""


class DamagedStock:

    def __init__(self, damage_id, arrival, quantity_damaged, damage_description, date_recorded):
        # TODO: store each attribute as private and check the rules.
        pass

    def resolve(self, resolution):
        # TODO: choose what happened to the tins
        pass

    def get_details(self):
        # TODO: return the info as text
        pass
