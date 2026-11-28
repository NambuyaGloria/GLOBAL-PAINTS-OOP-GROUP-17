"""
Delivery          OWNER: Member 6          BUILD ROUND: 4

WHAT IT IS:
    Taking one released StockOut to its destination with one vehicle and one driver.

WHAT TO STORE (attributes, make them private):
    delivery_id      - unique number
    stock_out        - the Sale or BranchTransfer being delivered
    vehicle          - a Vehicle object
    driver           - a Driver object
    destination      - where to
    departure_time   - set when started
    arrival_time     - set when finished
    received_by      - who received it
    delivery_status  - Scheduled -> In transit -> Delivered (or Failed)

WHAT IT MUST DO (methods):
    start_delivery(departure_time)                - Scheduled -> In transit
    complete_delivery(arrival_time, received_by)  - In transit -> Delivered
    mark_failed()                                 - In transit -> Failed

RULES (raise an error if broken):
    - the stock_out must already be processed
    - arrival time must be AFTER departure time
    - status must follow the order above, otherwise raise IllegalStateError

USES: StockOut, Vehicle, Driver
USED BY: FleetService
WRITE TESTS IN: m6_fleet/test_fleet.py
"""


class Delivery:

    def __init__(self, delivery_id, stock_out, vehicle, driver, destination):
        # TODO: store each attribute as private and check the rules.
        pass

    def start_delivery(self, departure_time):
        # TODO: Scheduled -> In transit
        pass

    def complete_delivery(self, arrival_time, received_by):
        # TODO: In transit -> Delivered
        pass

    def mark_failed(self):
        # TODO: In transit -> Failed
        pass
