"""
TESTS FOR: Supplier, RequisitionItem, Requisition, ProcurementService          OWNER: Member 1

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest m1_procurement.test_procurement      (from the Global_Paints_System folder)
RUN ALL TESTS:  python -m unittest discover -p "test_*.py"
"""
import unittest

# Add your imports here when the classes exist:
# from m1_procurement.supplier import Supplier
# from m1_procurement.requisition_item import RequisitionItem
# from m1_procurement.requisition import Requisition
# from m1_procurement.procurement_service import ProcurementService
# from m3_storage.product import Product (Member 3 builds this first)
# from shared.errors import ValidationError, IllegalStateError, InsufficientStockError


class ProcurementTests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_supplier_valid(self):
        # GIVEN:  Supplier('S1','Akzo Nobel','Kenya','+254700000000')
        # DO:     read the properties
        # EXPECT: values match
        self.skipTest("TODO: write this test")

    def test_supplier_empty_name(self):
        # GIVEN:  name = ''
        # DO:     create the Supplier
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_supplier_update_contact(self):
        # GIVEN:  a valid Supplier
        # DO:     update_contact('+254711111111')
        # EXPECT: contact changed; update_contact('') raises ValidationError
        self.skipTest("TODO: write this test")

    def test_requisition_item_line_total(self):
        # GIVEN:  RequisitionItem(product, 10, 150000)
        # DO:     get_line_total()
        # EXPECT: 1,500,000
        self.skipTest("TODO: write this test")

    def test_requisition_item_zero_quantity(self):
        # GIVEN:  quantity = 0
        # DO:     create the item
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_requisition_starts_as_draft(self):
        # GIVEN:  a new Requisition
        # DO:     read status
        # EXPECT: 'Draft'
        self.skipTest("TODO: write this test")

    def test_requisition_add_items(self):
        # GIVEN:  a Draft Requisition and two different products
        # DO:     add_item twice
        # EXPECT: two items; get_total_cost() is the sum
        self.skipTest("TODO: write this test")

    def test_requisition_duplicate_product(self):
        # GIVEN:  a Requisition with product A already added
        # DO:     add product A again
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")

    def test_requisition_submit_without_items(self):
        # GIVEN:  an empty Draft Requisition
        # DO:     submit()
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_requisition_status_order(self):
        # GIVEN:  a Requisition with one item
        # DO:     submit(), approve()
        # EXPECT: status is 'Approved'
        self.skipTest("TODO: write this test")

    def test_requisition_approve_before_submit(self):
        # GIVEN:  a Draft Requisition
        # DO:     approve()
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_requisition_no_items_after_submit(self):
        # GIVEN:  a Submitted Requisition
        # DO:     add_item(...)
        # EXPECT: IllegalStateError
        self.skipTest("TODO: write this test")

    def test_service_create_requisition(self):
        # GIVEN:  ProcurementService with one supplier added
        # DO:     create_requisition(supplier, 'Paula')
        # EXPECT: a Draft Requisition is stored and can be found with get_requisition()
        self.skipTest("TODO: write this test")

    def test_service_unknown_supplier(self):
        # GIVEN:  a Supplier that was NOT added to the service
        # DO:     create_requisition(...)
        # EXPECT: ValidationError
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
