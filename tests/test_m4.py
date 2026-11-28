"""
TESTS FOR: StockOutItem, StockOut, Sale, BranchTransfer          OWNER: Member 4          FILE: tests/test_m4.py

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest tests.test_m4      (from the global_paints folder)
RUN ALL TESTS:  python -m unittest discover -s tests -t .
"""
import unittest

# Add your imports here when the classes exist:
# from m4_stockout import StockOut, Sale, BranchTransfer
# from m5_distribution import Customer
# from m2_warehouse import InventoryService   (needed to test process())
# from m3_storage import Product
# from errors import ValidationError, IllegalStateError, InsufficientStockError


class M4Tests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_stockout_cannot_be_created(self):
        # GIVEN:  nothing
        # DO:     StockOut(...)
        # EXPECT: TypeError (it is abstract)
        self.skipTest("TODO: write this test")

    def test_sale_needs_customer(self):
        # GIVEN:  customer = None
        # DO:     create the Sale
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_sale_item_needs_price(self):
        # GIVEN:  a Sale
        # DO:     add_item(product, 5) with no price
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_sale_total_value(self):
        # GIVEN:  a Sale with 2 x 100 and 3 x 50
        # DO:     get_total_value()
        # EXPECT: 350
        self.skipTest("TODO: write this test")

    def test_transfer_total_value_is_zero(self):
        # GIVEN:  a BranchTransfer with items
        # DO:     get_total_value()
        # EXPECT: 0
        self.skipTest("TODO: write this test")

    def test_process_reduces_stock(self):
        # GIVEN:  Storage has 100; a Sale for 30
        # DO:     process(inventory_service)
        # EXPECT: stock is 70 and is_released() is True
        self.skipTest("TODO: write this test")

    def test_process_twice_rejected(self):
        # GIVEN:  a processed Sale
        # DO:     process again
        # EXPECT: IllegalStateError, stock reduced only once
        self.skipTest("TODO: write this test")

    def test_process_without_items(self):
        # GIVEN:  a Sale with no items
        # DO:     process
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_process_too_much_stock(self):
        # GIVEN:  Storage has 10; a Sale for 11
        # DO:     process
        # EXPECT: InsufficientStockError, stock still 10
        self.skipTest("TODO: write this test")

    def test_transfer_status_flow(self):
        # GIVEN:  a BranchTransfer
        # DO:     process(), then confirm_receipt('Kireka clerk', date)
        # EXPECT: status goes Pending -> Dispatched -> Received
        self.skipTest("TODO: write this test")

    def test_confirm_before_dispatch(self):
        # GIVEN:  a BranchTransfer that is not processed
        # DO:     confirm_receipt(...)
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_confirm_does_not_add_stock(self):
        # GIVEN:  a dispatched transfer of 30 from stock 100
        # DO:     confirm_receipt(...)
        # EXPECT: Namanve stock is still 70
        self.skipTest("TODO: write this test")

    def test_item_line_total(self):
        # GIVEN:  StockOutItem(product, 5, 200)
        # DO:     get_line_total()
        # EXPECT: 1000
        self.skipTest("TODO: write this test")

    def test_item_zero_quantity(self):
        # GIVEN:  quantity = 0
        # DO:     create the StockOutItem
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
