"""
Sale          OWNER: Member 4          BUILD ROUND: 4

WHAT IT IS:
    Paint sold to a customer. A CHILD of StockOut.

WHAT TO STORE (attributes, make them private):
    customer         - a Customer object
    (from StockOut)  - stock_out_id, transaction_date, authorized_by, items

WHAT IT MUST DO (methods):
    process(inventory_service)               - take the stock out and mark it done
    get_total_value()                        - the money from the sale (sum of line totals)
    add_item(product, quantity, unit_price)  - same as the parent, but the price is REQUIRED

RULES (raise an error if broken):
    - a sale must have a customer
    - every item must have a price
    - the price is fixed at the time of the sale

USES: StockOut, Customer
USED BY: DistributionService
WRITE TESTS IN: m4_stockout/test_stockout.py
"""

from m4_stockout.stock_out import StockOut


class Sale(StockOut):

    def __init__(self, stock_out_id, transaction_date, authorized_by, customer):
        # TODO: store each attribute as private and check the rules.
        # TODO: call super().__init__(stock_out_id, transaction_date, authorized_by) first.
        pass

    def process(self, inventory_service):
        # TODO: take the stock out and mark it done
        pass

    def get_total_value(self):
        # TODO: the money from the sale (sum of line totals)
        pass

    def add_item(self, product, quantity, unit_price):
        # TODO: same as the parent, but the price is REQUIRED
        pass
