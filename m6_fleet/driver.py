"""
Driver          OWNER: Member 6          BUILD ROUND: 1

WHAT IT IS:
    A driver and their driving permit.

WHAT TO STORE (attributes, make them private):
    driver_id           - unique number
    first_name          - first name
    last_name           - last name
    phone_number        - phone
    permit_number       - permit number
    permit_class        - permit class
    permit_expiry_date  - a date
    driver_status       - Available / On delivery / Suspended

WHAT IT MUST DO (methods):
    get_full_name()            - first and last name
    has_valid_permit(on_date)  - True if permit has not expired on that date
    is_available()             - True if the driver can take a new delivery
    set_status(status)         - change the status

RULES (raise an error if broken):
    - names and permit number cannot be empty
    - starts as Available

USES: nothing
USED BY: Delivery, FleetService
WRITE TESTS IN: m6_fleet/test_fleet.py
"""


class Driver:

    def __init__(self, driver_id, first_name, last_name, phone_number, permit_number, permit_class, permit_expiry_date):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_full_name(self):
        # TODO: first and last name
        pass

    def has_valid_permit(self, on_date):
        # TODO: True if permit has not expired on that date
        pass

    def is_available(self):
        # TODO: True if the driver can take a new delivery
        pass

    def set_status(self, status):
        # TODO: change the status
        pass
