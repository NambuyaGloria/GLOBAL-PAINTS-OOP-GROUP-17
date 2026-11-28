"""
StockOut          OWNER: Member 4          BUILD ROUND: 3

WHAT IT IS:
    Paint leaving Namanve. This is the PARENT class. Every stock-out is either a Sale or a BranchTransfer, never just a StockOut.

WHAT TO STORE (attributes, make them private):
    stock_out_id      - unique number
    transaction_date  - the date
    authorized_by     - who approved it
    items             - list of StockOutItem
    released          - False until process() is done

WHAT IT MUST DO (methods):
    add_item(product, quantity, unit_price=None)  - add a line
    process(inventory_service)                    - ABSTRACT: take the stock out. Each child does it its own way
    get_total_value()                             - ABSTRACT: money value. Each child does it its own way
    is_released()                                 - True once processed

RULES (raise an error if broken):
    - it cannot be created directly (it is abstract)
    - it needs at least 1 item before process()
    - process() can only run once
    - no items can be added after processing
    - if any line has too little stock, take nothing

USES: StockOutItem
USED BY: Sale, BranchTransfer
WRITE TESTS IN: m4_stockout/test_stockout.py
"""

from abc import ABC, abstractmethod


class StockOut(ABC):

    def __init__(self, stock_out_id, transaction_date, authorized_by):
        # TODO: store each attribute as private and check the rules.
        pass

    def add_item(self, product, quantity, unit_price=None):
        # TODO: add a line
        pass

    @abstractmethod
    def process(self, inventory_service):
        # TODO: ABSTRACT: take the stock out. Each child does it its own way
        pass

    @abstractmethod
    def get_total_value(self):
        # TODO: ABSTRACT: money value. Each child does it its own way
        pass

    def is_released(self):
        # TODO: True once processed
        pass
