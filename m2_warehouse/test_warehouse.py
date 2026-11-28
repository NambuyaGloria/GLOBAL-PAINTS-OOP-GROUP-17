"""
TESTS FOR: StockArrival, StockIn, DamagedStock, InventoryService          OWNER: Member 2
Use the 1000 / 950 / 100 example from docs/HOW_IT_WORKS.md.

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest m2_warehouse.test_warehouse      (from the Global_Paints_System folder)
RUN ALL TESTS:  python -m unittest discover -p "test_*.py"
"""
import unittest

# Add your imports here when the classes exist:
# from m2_warehouse.stock_arrival import StockArrival
# from m2_warehouse.inventory_service import InventoryService
# from m1_procurement.supplier import Supplier   (to make an Approved requisition in setUp)
# from m1_procurement.requisition import Requisition
# from m3_storage.product import Product
# from shared.errors import ValidationError, IllegalStateError, InsufficientStockError


class WarehouseTests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_arrival_shortage(self):
        # GIVEN:  an arrival with expected 1000, received 950
        # DO:     get_shortage()
        # EXPECT: 50
        self.skipTest("TODO: write this test")

    def test_arrival_no_shortage(self):
        # GIVEN:  expected 1000, received 1000
        # DO:     get_shortage()
        # EXPECT: 0
        self.skipTest("TODO: write this test")

    def test_arrival_received_more_than_expected(self):
        # GIVEN:  expected 100, received 101
        # DO:     create the arrival
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_arrival_expected_more_than_requested(self):
        # GIVEN:  requisition item requested 500
        # DO:     expected 600
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_receive_needs_approved_requisition(self):
        # GIVEN:  a Draft requisition
        # DO:     record_arrival(...)
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_inspect_partly_damaged(self):
        # GIVEN:  arrival 1000 expected, 950 received
        # DO:     inspect_and_post(arrival, 100, 'torn tins', 'Amina')
        # EXPECT: StockIn 850, DamagedStock 100, shortage 50, status 'Partially damaged', Storage +850, is_balanced() True
        self.skipTest("TODO: write this test")

    def test_inspect_good_condition(self):
        # GIVEN:  arrival 100 expected, 100 received
        # DO:     inspect_and_post(arrival, 0, '', 'Amina')
        # EXPECT: status 'Good condition', Storage +100, no DamagedStock created
        self.skipTest("TODO: write this test")

    def test_inspect_fully_damaged(self):
        # GIVEN:  arrival 100 received
        # DO:     inspect with 100 damaged
        # EXPECT: status 'Fully damaged', Storage unchanged
        self.skipTest("TODO: write this test")

    def test_inspect_no_goods_received(self):
        # GIVEN:  arrival with received 0
        # DO:     inspect_and_post(arrival, 0, '', 'Amina')
        # EXPECT: status 'No goods received', nothing posted
        self.skipTest("TODO: write this test")

    def test_inspect_twice_rejected(self):
        # GIVEN:  an arrival already inspected
        # DO:     inspect_and_post again
        # EXPECT: IllegalStateError, Storage not increased twice
        self.skipTest("TODO: write this test")

    def test_damaged_more_than_received(self):
        # GIVEN:  received 50
        # DO:     damaged 60
        # EXPECT: ValidationError, nothing changed
        self.skipTest("TODO: write this test")

    def test_stock_in_uses_arrival_product(self):
        # GIVEN:  an inspected arrival
        # DO:     read stock_in.product
        # EXPECT: same product as the arrival's product
        self.skipTest("TODO: write this test")

    def test_damaged_resolve_once(self):
        # GIVEN:  a DamagedStock record 'Pending'
        # DO:     resolve('Written off') then resolve('Reworked')
        # EXPECT: first works, second raises IllegalStateError
        self.skipTest("TODO: write this test")

    def test_product_code_must_be_unique(self):
        # GIVEN:  two Products with the same product_code
        # DO:     register both in InventoryService
        # EXPECT: second raises ValidationError
        self.skipTest("TODO: write this test")

    def test_release_items_all_or_nothing(self):
        # GIVEN:  Storage: product A 10, product B 1; items A x5 and B x2
        # DO:     release_items(items)
        # EXPECT: InsufficientStockError and A is still 10
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
