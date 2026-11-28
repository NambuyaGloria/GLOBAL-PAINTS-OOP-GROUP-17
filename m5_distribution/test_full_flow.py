"""
TESTS FOR: the whole story, order to delivery (what main.py does)          OWNER: Member 5
Do this LAST, after everyone's classes work.

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest m5_distribution.test_full_flow      (from the Global_Paints_System folder)
RUN ALL TESTS:  python -m unittest discover -p "test_*.py"
"""
import unittest

# Add your imports here when the classes exist:
# from m1_procurement.procurement_service import ProcurementService
# from m2_warehouse.inventory_service import InventoryService
# from m5_distribution.distribution_service import DistributionService
# from m6_fleet.fleet_service import FleetService
# from shared.errors import ValidationError, IllegalStateError, InsufficientStockError


class FullFlowTests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_full_story(self):
        # GIVEN:  supplier, product, approved requisition for 1000
        # DO:     receive 950, inspect with 100 damaged, sell 200 at 1500, transfer 300 to Kireka, deliver the sale
        # EXPECT: stock is 350, revenue is 300000, accepted 850 + damaged 100 = 950, delivery is 'Delivered'
        self.skipTest("TODO: write this test")

    def test_overselling_rejected(self):
        # GIVEN:  stock of 350 after the story
        # DO:     try to sell 400
        # EXPECT: InsufficientStockError and stock is still 350
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
