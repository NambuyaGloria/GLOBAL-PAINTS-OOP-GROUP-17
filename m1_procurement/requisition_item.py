"""
RequisitionItem          OWNER: Member 1          BUILD ROUND: 2

WHAT IT IS:
    One line on an order: which product and how many.

WHAT TO STORE (attributes, make them private):
    product             - a Product object
    quantity_requested  - how many tins we ask for
    unit_price          - price per tin

WHAT IT MUST DO (methods):
    get_line_total()               - quantity x price
    update_quantity(new_quantity)  - change the quantity

RULES (raise an error if broken):
    - quantity must be a whole number more than 0
    - price cannot be negative

USES: Product
USED BY: Requisition
WRITE TESTS IN: m1_procurement/test_procurement.py
"""


class RequisitionItem:

    def __init__(self, product, quantity_requested, unit_price):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_line_total(self):
        # TODO: quantity x price
        pass

    def update_quantity(self, new_quantity):
        # TODO: change the quantity
        pass
