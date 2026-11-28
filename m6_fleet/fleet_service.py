"""
FleetService          OWNER: Member 6          BUILD ROUND: 5

WHAT IT IS:
    The manager for vehicles, drivers and deliveries.

WHAT IT KEEPS:
    - a dictionary of vehicles
    - a dictionary of drivers
    - a dictionary of deliveries

WHAT IT MUST DO (methods):
    add_vehicle(vehicle)                                        - store a vehicle
    add_driver(driver)                                          - store a driver
    check_eligibility(vehicle, driver, on_date)                 - vehicle available and insured, driver available with a valid permit
    schedule_delivery(stock_out, vehicle, driver, destination)  - make a Delivery after the check
    start_delivery(delivery, departure_time)                    - start it, vehicle and driver become On delivery
    complete_delivery(delivery, arrival_time, received_by)      - finish it, vehicle and driver become Available

RULES:
    - registration numbers must be unique
    - no delivery if the permit or insurance has expired

WRITE TESTS IN: m6_fleet/test_fleet.py
"""


class FleetService:

    def __init__(self):
        # TODO: create the empty dictionaries / lists listed above.
        pass

    def add_vehicle(self, vehicle):
        # TODO: store a vehicle
        pass

    def add_driver(self, driver):
        # TODO: store a driver
        pass

    def check_eligibility(self, vehicle, driver, on_date):
        # TODO: vehicle available and insured, driver available with a valid permit
        pass

    def schedule_delivery(self, stock_out, vehicle, driver, destination):
        # TODO: make a Delivery after the check
        pass

    def start_delivery(self, delivery, departure_time):
        # TODO: start it, vehicle and driver become On delivery
        pass

    def complete_delivery(self, delivery, arrival_time, received_by):
        # TODO: finish it, vehicle and driver become Available
        pass
