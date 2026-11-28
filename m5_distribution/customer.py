"""
Customer          OWNER: Member 5          BUILD ROUND: 1

WHAT IT IS:
    A person or company that buys paint.

WHAT TO STORE (attributes, make them private):
    customer_id    - unique number
    customer_name  - name
    phone_number   - phone
    address        - address

WHAT IT MUST DO (methods):
    get_details()                          - return the info as text
    update_contact(phone_number, address)  - change phone and address

RULES (raise an error if broken):
    - no field can be empty

USES: nothing
USED BY: Sale
WRITE TESTS IN: m5_distribution/test_distribution.py
"""


class Customer:

    def __init__(self, customer_id, customer_name, phone_number, address):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_details(self):
        # TODO: return the info as text
        pass

    def update_contact(self, phone_number, address):
        # TODO: change phone and address
        pass
