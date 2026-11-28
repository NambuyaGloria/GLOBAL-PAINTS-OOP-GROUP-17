"""
TESTS FOR: Product, Role, User, Storage          OWNER: Member 3

HOW TO WRITE EACH TEST (3 steps):
    1. GIVEN   - make the objects you need
    2. DO      - do ONE thing
    3. EXPECT  - check the result:  self.assertEqual(a, b)   or   with self.assertRaises(ValidationError): ...
Then delete the self.skipTest(...) line.

RUN THIS FILE:  python -m unittest m3_storage.test_storage      (from the Global_Paints_System folder)
RUN ALL TESTS:  python -m unittest discover -p "test_*.py"
"""
import unittest

# Add your imports here when the classes exist:
# from m3_storage.product import Product
# from m3_storage.role import Role
# from m3_storage.user import User
# from m3_storage.storage import Storage
# from shared.errors import ValidationError, IllegalStateError, InsufficientStockError


class StorageTests(unittest.TestCase):

    def setUp(self):
        # TODO (optional): make objects that many tests need. Runs before EACH test.
        pass

    def test_product_valid(self):
        # GIVEN:  Product('P001','PNT-001','Sunshine White 20L','Paint',150000)
        # DO:     read the properties
        # EXPECT: each property returns what you passed in
        self.skipTest("TODO: write this test")

    def test_product_empty_name(self):
        # GIVEN:  a name of ''
        # DO:     create the Product
        # EXPECT: ValidationError is raised
        self.skipTest("TODO: write this test")

    def test_product_negative_price(self):
        # GIVEN:  unit_price = -1
        # DO:     create the Product
        # EXPECT: ValidationError is raised
        self.skipTest("TODO: write this test")

    def test_product_update_price_rejects_negative(self):
        # GIVEN:  a valid Product
        # DO:     update_price(-5)
        # EXPECT: ValidationError, and the old price is unchanged
        self.skipTest("TODO: write this test")

    def test_role_and_user_valid(self):
        # GIVEN:  a Role('R1','Store Keeper')
        # DO:     User('U1','amina',role)
        # EXPECT: user.role is the same Role
        self.skipTest("TODO: write this test")

    def test_user_without_role(self):
        # GIVEN:  role = None or a string
        # DO:     create the User
        # EXPECT: ValidationError is raised
        self.skipTest("TODO: write this test")

    def test_storage_starts_with_given_quantity(self):
        # GIVEN:  Storage(product, 100)
        # DO:     get_quantity()
        # EXPECT: returns 100
        self.skipTest("TODO: write this test")

    def test_storage_add_stock(self):
        # GIVEN:  Storage(product, 100)
        # DO:     add_stock(50)
        # EXPECT: get_quantity() is 150
        self.skipTest("TODO: write this test")

    def test_storage_remove_stock(self):
        # GIVEN:  Storage(product, 100)
        # DO:     remove_stock(30)
        # EXPECT: get_quantity() is 70
        self.skipTest("TODO: write this test")

    def test_storage_insufficient_stock(self):
        # GIVEN:  Storage(product, 10)
        # DO:     remove_stock(11)
        # EXPECT: InsufficientStockError, and quantity is still 10
        self.skipTest("TODO: write this test")

    def test_storage_invalid_quantities(self):
        # GIVEN:  Storage(product, 10)
        # DO:     add_stock / remove_stock with 0, -5, 2.5 and 'abc'
        # EXPECT: ValidationError each time
        self.skipTest("TODO: write this test")

    def test_storage_negative_start_rejected(self):
        # GIVEN:  a starting quantity of -1
        # DO:     create the Storage
        # EXPECT: ValidationError is raised
        self.skipTest("TODO: write this test")

    def test_storage_check_availability(self):
        # GIVEN:  Storage(product, 10)
        # DO:     check_availability(10) and check_availability(11)
        # EXPECT: True then False
        self.skipTest("TODO: write this test")

    def test_storage_quantity_cannot_be_set_directly(self):
        # GIVEN:  Storage(product, 10)
        # DO:     storage.quantity_available = 999
        # EXPECT: AttributeError (no setter), quantity unchanged
        self.skipTest("TODO: write this test")


if __name__ == "__main__":
    unittest.main()
