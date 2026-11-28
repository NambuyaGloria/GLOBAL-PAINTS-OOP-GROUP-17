"""
TESTS FOR: Vehicle, Driver, Delivery, FleetService          OWNER: Member 6          FILE: tests/test_m6.py

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest tests.test_m6      (from the global_paints folder)
RUN ALL TESTS:  python -m unittest discover -s tests -t .
"""
import unittest

# Add your imports here when the classes exist:
# from datetime import date, datetime, timedelta
# from m6_fleet import Vehicle, Driver, Delivery, FleetService
# from m4_stockout import Sale   (Delivery needs a processed StockOut)
# from errors import ValidationError, IllegalStateError, InsufficientStockError


class M6Tests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_vehicle_valid(self):
        # GIVEN:  Vehicle('V1','UBA 123X','Truck',5000,date in the future,'Available')
        # DO:     read properties
        # EXPECT: values match
        self.skipTest("TODO: write this test")

    def test_vehicle_invalid_type(self):
        # GIVEN:  vehicle_type = 'Boat'
        # DO:     create the Vehicle
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_vehicle_invalid_capacity(self):
        # GIVEN:  carrying_capacity_kg = 0
        # DO:     create the Vehicle
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_vehicle_expired_insurance(self):
        # GIVEN:  insurance expired yesterday
        # DO:     is_insured(date.today())
        # EXPECT: False
        self.skipTest("TODO: write this test")

    def test_driver_full_name(self):
        # GIVEN:  Driver('D1','John','Okello',...)
        # DO:     get_full_name()
        # EXPECT: 'John Okello'
        self.skipTest("TODO: write this test")

    def test_driver_expired_permit(self):
        # GIVEN:  permit expired yesterday
        # DO:     has_valid_permit(date.today())
        # EXPECT: False
        self.skipTest("TODO: write this test")

    def test_delivery_needs_released_stockout(self):
        # GIVEN:  a StockOut that is NOT processed
        # DO:     create the Delivery
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_delivery_arrival_before_departure(self):
        # GIVEN:  an In transit Delivery departing 10:00
        # DO:     complete_delivery(arrival 09:00, 'Mukasa')
        # EXPECT: ValidationError (or IllegalStateError, agree as a group)
        self.skipTest("TODO: write this test")

    def test_delivery_illegal_status_change(self):
        # GIVEN:  a Scheduled Delivery
        # DO:     complete_delivery(...) without starting
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_fleet_duplicate_registration(self):
        # GIVEN:  two vehicles with the same registration number
        # DO:     add both
        # EXPECT: second raises ValidationError
        self.skipTest("TODO: write this test")

    def test_fleet_expired_permit_rejected(self):
        # GIVEN:  a driver with an expired permit
        # DO:     schedule_delivery(...)
        # EXPECT: IllegalStateError or ValidationError (agree as a group)
        self.skipTest("TODO: write this test")

    def test_fleet_expired_insurance_rejected(self):
        # GIVEN:  a vehicle with expired insurance
        # DO:     schedule_delivery(...)
        # EXPECT: error as above
        self.skipTest("TODO: write this test")

    def test_fleet_full_cycle(self):
        # GIVEN:  valid vehicle, driver and a released StockOut
        # DO:     schedule, start, complete
        # EXPECT: Delivery 'Delivered'; vehicle and driver were 'On delivery' during, and 'Available' after
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
