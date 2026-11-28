"""
Vehicle          OWNER: Member 6          BUILD ROUND: 1

WHAT IT IS:
    A vehicle that can deliver paint.

WHAT TO STORE (attributes, make them private):
    vehicle_id             - unique number
    registration_number    - number plate, must be unique
    vehicle_type           - Truck, Jaj or Car
    carrying_capacity_kg   - how much it can carry
    insurance_expiry_date  - a date
    vehicle_status         - Available / On delivery / Out of service

WHAT IT MUST DO (methods):
    is_insured(on_date)  - True if insurance has not expired on that date
    is_available()       - True if it can take a new delivery
    set_status(status)   - change the status

RULES (raise an error if broken):
    - registration cannot be empty
    - capacity must be more than 0
    - type must be Truck, Jaj or Car
    - starts as Available

USES: nothing
USED BY: Delivery, FleetService
WRITE TESTS IN: m6_fleet/test_fleet.py
"""


class Vehicle:

    def __init__(self, vehicle_id, registration_number, vehicle_type, carrying_capacity_kg, insurance_expiry_date):
        # TODO: store each attribute as private and check the rules.
        pass

    def is_insured(self, on_date):
        # TODO: True if insurance has not expired on that date
        pass

    def is_available(self):
        # TODO: True if it can take a new delivery
        pass

    def set_status(self, status):
        # TODO: change the status
        pass
