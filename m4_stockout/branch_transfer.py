"""
BranchTransfer          OWNER: Member 4          BUILD ROUND: 4

WHAT IT IS:
    Paint sent to our Kireka branch. NOT a sale. A CHILD of StockOut.

WHAT TO STORE (attributes, make them private):
    destination_branch  - e.g. Kireka
    transfer_status     - Pending -> Dispatched -> Received
    received_by         - who received it at Kireka
    date_received       - the date
    (from StockOut)     - stock_out_id, transaction_date, authorized_by, items

WHAT IT MUST DO (methods):
    process(inventory_service)                   - take the stock out and set status to Dispatched
    confirm_receipt(received_by, date_received)  - Dispatched -> Received
    get_total_value()                            - always 0 (a transfer is not revenue)

RULES (raise an error if broken):
    - destination cannot be empty
    - receipt can only be confirmed after Dispatched
    - confirming receipt does NOT add stock at Namanve (Kireka is not tracked)

USES: StockOut
USED BY: DistributionService
WRITE TESTS IN: m4_stockout/test_stockout.py
"""

from m4_stockout.stock_out import StockOut


class BranchTransfer(StockOut):

    def __init__(self, stock_out_id, transaction_date, authorized_by, destination_branch):
        # TODO: store each attribute as private and check the rules.
        # TODO: call super().__init__(stock_out_id, transaction_date, authorized_by) first.
        pass

    def process(self, inventory_service):
        # TODO: take the stock out and set status to Dispatched
        pass

    def confirm_receipt(self, received_by, date_received):
        # TODO: Dispatched -> Received
        pass

    def get_total_value(self):
        # TODO: always 0 (a transfer is not revenue)
        pass
