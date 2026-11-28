"""
StockOutItem          OWNER: Member 4          BUILD ROUND: 2

WHAT IT IS:
    One line of paint going out: which product, how many, and the price.

WHAT TO STORE (attributes, make them private):
    product     - a Product object
    quantity    - how many tins
    unit_price  - price per tin (sales only, otherwise None)

WHAT IT MUST DO (methods):
    get_line_total()  - quantity x price (0 if no price)

RULES (raise an error if broken):
    - quantity must be more than 0
    - price cannot be negative

USES: Product
USED BY: StockOut
WRITE TESTS IN: m4_stockout/test_stockout.py
"""


class StockOutItem:

    def __init__(self, product, quantity, unit_price):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_line_total(self):
        # TODO: quantity x price (0 if no price)
        pass
