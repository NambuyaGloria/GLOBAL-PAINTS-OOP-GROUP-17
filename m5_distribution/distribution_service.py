"""
DistributionService          OWNER: Member 5          BUILD ROUND: 5

WHAT IT IS:
    The manager for sales and branch transfers. It treats every StockOut the same way.

WHAT IT KEEPS:
    - a dictionary of customers
    - a list of processed stock-outs

WHAT IT MUST DO (methods):
    add_customer(customer)                              - store a customer
    create_sale(customer, authorized_by, lines)         - make a Sale from (product, quantity, price) lines
    create_transfer(destination, authorized_by, lines)  - make a BranchTransfer
    process(stock_out)                                  - call stock_out.process(...)
    process_all(stock_outs)                             - process a mixed list of sales and transfers in ONE loop
    total_revenue()                                     - add up get_total_value() of all processed

RULES:
    - do NOT check 'is it a Sale?' with isinstance. Just call process() and let each class do its own thing (this is polymorphism)

WRITE TESTS IN: m5_distribution/test_distribution.py
"""


class DistributionService:

    def __init__(self):
        # TODO: create the empty dictionaries / lists listed above.
        pass

    def add_customer(self, customer):
        # TODO: store a customer
        pass

    def create_sale(self, customer, authorized_by, lines):
        # TODO: make a Sale from (product, quantity, price) lines
        pass

    def create_transfer(self, destination, authorized_by, lines):
        # TODO: make a BranchTransfer
        pass

    def process(self, stock_out):
        # TODO: call stock_out.process(...)
        pass

    def process_all(self, stock_outs):
        # TODO: process a mixed list of sales and transfers in ONE loop
        pass

    def total_revenue(self):
        # TODO: add up get_total_value() of all processed
        pass
