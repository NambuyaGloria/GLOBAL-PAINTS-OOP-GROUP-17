"""
Supplier          OWNER: Member 1          BUILD ROUND: 1

WHAT IT IS:
    A company abroad that we buy paint from.

WHAT TO STORE (attributes, make them private):
    supplier_id     - unique number
    supplier_name   - company name
    country         - where they are
    contact_number  - phone number

WHAT IT MUST DO (methods):
    get_details()               - return the info as text
    update_contact(new_number)  - change the phone number

RULES (raise an error if broken):
    - no field can be empty

USES: nothing
USED BY: Requisition
WRITE TESTS IN: m1_procurement/test_procurement.py
"""


class Supplier:

    def __init__(self, supplier_id, supplier_name, country, contact_number):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_details(self):
        # TODO: return the info as text
        pass

    def update_contact(self, new_number):
        # TODO: change the phone number
        pass
