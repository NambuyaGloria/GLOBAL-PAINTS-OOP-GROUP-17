"""
ProcurementService          OWNER: Member 1          BUILD ROUND: 5

WHAT IT IS:
    The manager for suppliers and orders.

WHAT IT KEEPS:
    - a dictionary of suppliers
    - a dictionary of requisitions

WHAT IT MUST DO (methods):
    add_supplier(supplier)                     - store a supplier
    create_requisition(supplier, prepared_by)  - make a new Draft requisition with an id like REQ-001
    get_requisition(requisition_id)            - find one
    list_requisitions()                        - return all

RULES:
    - the supplier must already be stored
    - ids are made by the service, nobody types them

WRITE TESTS IN: m1_procurement/test_procurement.py
"""


class ProcurementService:

    def __init__(self):
        # TODO: create the empty dictionaries / lists listed above.
        pass

    def add_supplier(self, supplier):
        # TODO: store a supplier
        pass

    def create_requisition(self, supplier, prepared_by):
        # TODO: make a new Draft requisition with an id like REQ-001
        pass

    def get_requisition(self, requisition_id):
        # TODO: find one
        pass

    def list_requisitions(self):
        # TODO: return all
        pass
