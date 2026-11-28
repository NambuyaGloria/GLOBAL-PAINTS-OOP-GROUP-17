"""
TESTS FOR: Customer, DistributionService          OWNER: Member 5

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest m5_distribution.test_distribution      (from the Global_Paints_System folder)
RUN ALL TESTS:  python -m unittest discover -p "test_*.py"
"""
import unittest

# Add your imports here when the classes exist:
# from m5_distribution.customer import Customer
# from m5_distribution.distribution_service import DistributionService
# from m2_warehouse.inventory_service import InventoryService
# from m3_storage.product import Product
# from shared.errors import ValidationError, IllegalStateError, InsufficientStockError


class DistributionTests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_customer_valid_and_invalid(self):
        # GIVEN:  Customer('C1','Mukasa','+256700000000','Kampala')
        # DO:     also try name ''
        # EXPECT: valid works, empty raises ValidationError
        self.skipTest("TODO: write this test")

    def test_create_sale_through_service(self):
        # GIVEN:  DistributionService with a customer and stock
        # DO:     create_sale(customer, 'Amina', [(product, 5, 200)])
        # EXPECT: a Sale object with one item
        self.skipTest("TODO: write this test")

    def test_process_all_polymorphism(self):
        # GIVEN:  one Sale and one BranchTransfer in a list
        # DO:     process_all(list)
        # EXPECT: both processed with one loop, stock reduced by both
        self.skipTest("TODO: write this test")

    def test_total_revenue_ignores_transfers(self):
        # GIVEN:  a processed Sale (value 1000) and a processed transfer
        # DO:     total_revenue()
        # EXPECT: 1000 (the transfer adds nothing)
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
