"""
MEMBER 6: Fleet          FILE: m6_fleet.py          TESTS: tests/test_m6.py

YOUR JOB:
    DELIVERY: vehicles, drivers, and checking permit and insurance before a delivery.

CLASSES IN THIS FILE (build in this order, top to bottom):
    1. Vehicle
    2. Driver
    3. Delivery
    4. FleetService

YOU NEED FROM OTHERS:
    - StockOut (and Sale) from Member 4, for Delivery
    (If it is not ready yet, write your class from the notes in its section and test it later.)

OTHERS NEED FROM YOU:
    - Member 5 uses your FleetService in main.py.

WHAT TO EXPECT:
    Every class below has the same sections:
      WHAT IT IS / WHAT TO STORE / WHAT IT MUST DO / RULES     what you are building
      EXPECTED BEHAVIOUR                                       examples of how it should act when finished
      STEPS                                                    what to write, in order
      DONE WHEN                                                the tests that must pass
    When every class is done, all tests in tests/test_m6.py pass and there is no "# TODO" left.

HOW TO WORK:
    1. Go to the first class below. Read all its sections.
    2. Replace each "# TODO" with code, following the STEPS. Copy the pattern in README.md.
    3. Write its tests in tests/test_m6.py (the GIVEN / DO / EXPECT notes tell you what) and run them.
    4. Commit. Then do the next class.
"""

# Import what you need from other members' files, for example:
# from m4_stockout import StockOut
# (Add the import only when you use the class. If Python complains about a circular import, import inside the method.)

# =====================================================================
# Vehicle      (build round 1)
# =====================================================================
class Vehicle:
    """
    WHAT IT IS:
        A vehicle that can deliver paint.

    WHAT TO STORE (make them private):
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

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        v = Vehicle("V1", "UBA 123X", "Truck", 5000, date(2027, 1, 1))
        v.vehicle_status                 ->  "Available"
        v.is_insured(date(2026, 12, 1))  ->  True       v.is_insured(date(2027, 2, 1))  ->  False
        Vehicle("V1", "UBA 123X", "Boat", 5000, ...)   ->  raises ValidationError
        Vehicle("V1", "UBA 123X", "Truck", 0, ...)      ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: registration cannot be empty; vehicle_type must be "Truck", "Jaj" or "Car"; capacity more than 0; insurance_expiry_date must be a date. Set vehicle_status to "Available".
        2. is_insured(on_date): True if insurance_expiry_date is on or after on_date.
        3. is_available(): True if the status is "Available".
        4. set_status(): the value must be "Available", "On delivery" or "Out of service" (else ValidationError).

    DONE WHEN:
        tests/test_m6.py: test_vehicle_valid, test_vehicle_invalid_type, test_vehicle_invalid_capacity, test_vehicle_expired_insurance all pass
    """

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

# =====================================================================
# Driver      (build round 1)
# =====================================================================
class Driver:
    """
    WHAT IT IS:
        A driver and their driving permit.

    WHAT TO STORE (make them private):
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

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        d = Driver("D1", "John", "Okello", "+256700000000", "P123", "B", date(2027, 1, 1))
        d.get_full_name()                 ->  "John Okello"
        d.has_valid_permit(date(2026, 12, 1))  ->  True      (after the expiry date -> False)
        d.set_status("Suspended")  then  d.is_available()  ->  False
        Driver("D1", "", "Okello", ...)   ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: first_name, last_name and permit_number cannot be empty; permit_expiry_date must be a date. Set driver_status to "Available".
        2. get_full_name(): first and last name together.
        3. has_valid_permit(on_date): True if permit_expiry_date is on or after on_date.
        4. is_available() and set_status(): the status must be "Available", "On delivery" or "Suspended".

    DONE WHEN:
        tests/test_m6.py: test_driver_full_name, test_driver_expired_permit all pass
    """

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

# =====================================================================
# Delivery      (build round 4)
# =====================================================================
class Delivery:
    """
    WHAT IT IS:
        Taking one released StockOut to its destination with one vehicle and one driver.

    WHAT TO STORE (make them private):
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

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        delivery = Delivery("DEL-001", sale, vehicle, driver, "Kampala")   # sale must be processed
        delivery.delivery_status   ->  "Scheduled"
        delivery.start_delivery(datetime(2026, 12, 1, 10, 0))   ->  "In transit"
        delivery.complete_delivery(datetime(2026, 12, 1, 9, 0), "Mukasa")   ->  raises ValidationError (before departure)
        delivery.complete_delivery(datetime(2026, 12, 1, 11, 0), "Mukasa")  ->  "Delivered"
        Delivery with a sale that was NOT processed  ->  raises IllegalStateError
        complete_delivery before start_delivery      ->  raises IllegalStateError

    STEPS (do them in this order):
        1. __init__: the stock_out must already be released (stock_out.is_released(), else IllegalStateError). Set delivery_status to "Scheduled". departure_time, arrival_time and received_by start as None.
        2. start_delivery(): only from "Scheduled" (else IllegalStateError). Save the departure time, status "In transit".
        3. complete_delivery(): only from "In transit". arrival_time must be AFTER departure_time (else ValidationError). Save the values, status "Delivered".
        4. mark_failed(): only from "In transit". Status "Failed".

    DONE WHEN:
        tests/test_m6.py: test_delivery_needs_released_stockout, test_delivery_arrival_before_departure, test_delivery_illegal_status_change all pass
    """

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

# =====================================================================
# FleetService      (build round 5)
# =====================================================================
class FleetService:
    """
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

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        fleet.add_vehicle(v);  fleet.add_driver(d)
        delivery = fleet.schedule_delivery(sale, v, d, "Kampala")
        fleet.start_delivery(delivery, departure)   ->  v.vehicle_status and d.driver_status are "On delivery"
        fleet.complete_delivery(delivery, arrival, "Mukasa")   ->  delivery "Delivered", vehicle and driver "Available" again
        a driver with an expired permit, or a vehicle with expired insurance  ->  raises IllegalStateError
        two vehicles with the same registration number  ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: three empty dictionaries: vehicles, drivers, deliveries.
        2. add_vehicle(): no two vehicles may have the same registration number (ValidationError). add_driver(): store by driver_id.
        3. check_eligibility(vehicle, driver, on_date): the vehicle must be available and insured, the driver available with a valid permit. If not, raise IllegalStateError with a clear message.
        4. schedule_delivery(): call check_eligibility with today's date, make the id (DEL-001...), create the Delivery, store it and return it.
        5. start_delivery(): check eligibility on the departure date, call delivery.start_delivery(), then set the vehicle and the driver to "On delivery".
        6. complete_delivery(): call delivery.complete_delivery(), then set the vehicle and the driver back to "Available".

    DONE WHEN:
        tests/test_m6.py: test_fleet_duplicate_registration, test_fleet_expired_permit_rejected, test_fleet_expired_insurance_rejected, test_fleet_full_cycle all pass
    """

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
