"""
Requisition          OWNER: Member 1          BUILD ROUND: 3

WHAT IT IS:
    An order sent to ONE supplier. It holds a list of RequisitionItems (it owns them).

WHAT TO STORE (attributes, make them private):
    requisition_id  - unique number
    supplier        - a Supplier object
    prepared_by     - name of the person
    date_requested  - the date
    status          - Draft -> Submitted -> Approved (or Cancelled)
    items           - list of RequisitionItem

WHAT IT MUST DO (methods):
    add_item(product, quantity, unit_price)  - add a line to the order
    submit()                                 - Draft -> Submitted
    approve()                                - Submitted -> Approved
    cancel()                                 - cancel the order
    get_total_cost()                         - add up all the lines

RULES (raise an error if broken):
    - a new requisition starts as Draft
    - items can only be added while it is Draft
    - it needs at least 1 item before submit()
    - the same product cannot be added twice
    - status must follow the order above, otherwise raise IllegalStateError

USES: Supplier, RequisitionItem, Product
USED BY: ProcurementService
WRITE TESTS IN: m1_procurement/test_procurement.py
"""


class Requisition:

    def __init__(self, requisition_id, supplier, prepared_by, date_requested):
        # TODO: store each attribute as private and check the rules.
        pass

    def add_item(self, product, quantity, unit_price):
        # TODO: add a line to the order
        pass

    def submit(self):
        # TODO: Draft -> Submitted
        pass

    def approve(self):
        # TODO: Submitted -> Approved
        pass

    def cancel(self):
        # TODO: cancel the order
        pass

    def get_total_cost(self):
        # TODO: add up all the lines
        pass
