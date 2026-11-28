"""
TESTS FOR: Product, Role, User, Storage          OWNER: Member 3          FILE: tests/test_m3.py

ALREADY FINISHED. All pass.
RUN THIS FILE:  python -m unittest tests.test_m3
RUN ALL TESTS:  python -m unittest discover -s tests -t .
"""
import unittest

from m3_storage import Product, Role, User, Storage
from errors import ValidationError, InsufficientStockError


class StorageTests(unittest.TestCase):

    def setUp(self):
        # Runs before each test, so every test starts fresh.
        self.product = Product("P001", "PNT-001", "Sunshine White", "Paint", 150000)
        self.storage = Storage(self.product, 100)

    # ----- Product -----
    def test_product_valid(self):
        self.assertEqual(self.product.product_name, "Sunshine White")
        self.assertEqual(self.product.unit_price, 150000)

    def test_product_empty_name(self):
        with self.assertRaises(ValidationError):
            Product("P002", "PNT-002", "", "Paint", 100)

    def test_product_negative_price(self):
        with self.assertRaises(ValidationError):
            Product("P002", "PNT-002", "Gloss", "Paint", -1)

    def test_product_update_price(self):
        self.product.update_price(160000)
        self.assertEqual(self.product.unit_price, 160000)

    def test_product_update_price_negative(self):
        with self.assertRaises(ValidationError):
            self.product.update_price(-5)
        self.assertEqual(self.product.unit_price, 150000)   # did not change

    # ----- Role and User -----
    def test_user_valid(self):
        role = Role("R1", "Store Keeper")
        user = User("U1", "amina", role)
        self.assertEqual(user.role.role_name, "Store Keeper")

    def test_role_empty_name(self):
        with self.assertRaises(ValidationError):
            Role("R1", "")

    def test_user_without_role(self):
        with self.assertRaises(ValidationError):
            User("U1", "amina", None)

    # ----- Storage -----
    def test_storage_starts_with_quantity(self):
        self.assertEqual(self.storage.get_quantity(), 100)

    def test_add_stock(self):
        self.storage.add_stock(50)
        self.assertEqual(self.storage.get_quantity(), 150)

    def test_remove_stock(self):
        self.storage.remove_stock(30)
        self.assertEqual(self.storage.get_quantity(), 70)

    def test_remove_too_much(self):
        with self.assertRaises(InsufficientStockError):
            self.storage.remove_stock(101)
        self.assertEqual(self.storage.get_quantity(), 100)   # did not change

    def test_zero_quantity(self):
        with self.assertRaises(ValidationError):
            self.storage.add_stock(0)

    def test_negative_quantity(self):
        with self.assertRaises(ValidationError):
            self.storage.remove_stock(-5)

    def test_negative_start(self):
        with self.assertRaises(ValidationError):
            Storage(self.product, -1)

    def test_check_availability(self):
        self.assertTrue(self.storage.check_availability(100))
        self.assertFalse(self.storage.check_availability(101))

    def test_cannot_set_quantity_directly(self):
        with self.assertRaises(AttributeError):
            self.storage.quantity_available = 999


if __name__ == "__main__":
    unittest.main()
