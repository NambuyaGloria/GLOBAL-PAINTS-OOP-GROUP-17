"""
Storage          OWNER: Member 3          BUILD ROUND: 2

WHAT IT IS:
    Keeps the number of tins of ONE product that we have at Namanve.

WHAT TO STORE (attributes, make them private):
    product             - which product this is
    quantity_available  - how many we have (PRIVATE)

WHAT IT MUST DO (methods):
    add_stock(quantity)           - add tins (good goods came in)
    remove_stock(quantity)        - take tins out (sold or sent)
    get_quantity()                - tell how many we have
    check_availability(quantity)  - True if we have at least that many

RULES (raise an error if broken):
    - quantity must be a whole number more than 0
    - stock can NEVER go below 0 (raise InsufficientStockError)
    - only good goods go in
    - nobody can set quantity_available directly

USES: Product
USED BY: InventoryService
WRITE TESTS IN: m3_storage/test_storage.py
"""


class Storage:

    def __init__(self, product, quantity_available):
        # TODO: store each attribute as private and check the rules.
        pass

    def add_stock(self, quantity):
        # TODO: add tins (good goods came in)
        pass

    def remove_stock(self, quantity):
        # TODO: take tins out (sold or sent)
        pass

    def get_quantity(self):
        # TODO: tell how many we have
        pass

    def check_availability(self, quantity):
        # TODO: True if we have at least that many
        pass
