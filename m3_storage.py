"""
MEMBER 3: Storage and the basics          FILE: m3_storage.py          TESTS: tests/test_m3.py

THIS FILE IS ALREADY FINISHED (code and tests). Read it, understand it, and be ready to explain it.

CLASSES IN THIS FILE:
    1. Product      one type of paint
    2. Role         a staff job title
    3. Storage      the stock count of ONE product (the important one)
    4. User         a staff member (optional, not in the database design)

OTHERS NEED FROM YOU:
    EVERYONE needs Product. Share this file with the group first.

WHAT TO EXPLAIN IN THE PRESENTATION (encapsulation):
    - the attributes are private (two underscores)
    - values are checked BEFORE they are stored
    - Storage has no setter, so the quantity can only change through add_stock and remove_stock
    - remove_stock checks first, so a failed removal changes nothing
"""
from errors import ValidationError, InsufficientStockError


# =====================================================================
# Product
# =====================================================================
class Product:

    def __init__(self, product_id, product_code, product_name, category, unit_price):
        if product_code.strip() == "" or product_name.strip() == "":
            raise ValidationError("Product code and name cannot be empty")
        if unit_price < 0:
            raise ValidationError("Price cannot be negative")

        # Two underscores = private. Outside code cannot change these directly.
        self.__product_id = product_id
        self.__product_code = product_code
        self.__product_name = product_name
        self.__category = category
        self.__unit_price = unit_price

    # Properties let other code READ the values.
    @property
    def product_id(self):
        return self.__product_id

    @property
    def product_code(self):
        return self.__product_code

    @property
    def product_name(self):
        return self.__product_name

    @property
    def category(self):
        return self.__category

    @property
    def unit_price(self):
        return self.__unit_price

    def get_details(self):
        return f"{self.__product_name} ({self.__product_code}) - {self.__unit_price}"

    def update_price(self, new_price):
        if new_price < 0:
            raise ValidationError("Price cannot be negative")
        self.__unit_price = new_price


# =====================================================================
# Role
# =====================================================================
class Role:

    def __init__(self, role_id, role_name):
        if role_name.strip() == "":
            raise ValidationError("Role name cannot be empty")
        self.__role_id = role_id
        self.__role_name = role_name

    @property
    def role_id(self):
        return self.__role_id

    @property
    def role_name(self):
        return self.__role_name

    def get_role_name(self):
        return self.__role_name


# =====================================================================
# Storage
# =====================================================================
class Storage:

    def __init__(self, product, quantity_available=0):
        if quantity_available < 0:
            raise ValidationError("Quantity cannot be negative")
        self.__product = product
        self.__quantity_available = quantity_available   # private

    @property
    def product(self):
        return self.__product

    # No setter here, so nobody can write storage.quantity_available = 5.
    # The quantity can only change through add_stock and remove_stock.
    @property
    def quantity_available(self):
        return self.__quantity_available

    def add_stock(self, quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValidationError("Quantity must be a whole number more than 0")
        self.__quantity_available += quantity

    def remove_stock(self, quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValidationError("Quantity must be a whole number more than 0")
        if quantity > self.__quantity_available:
            raise InsufficientStockError("Not enough stock")
        self.__quantity_available -= quantity

    def get_quantity(self):
        return self.__quantity_available

    def check_availability(self, quantity):
        return quantity <= self.__quantity_available


# =====================================================================
# User
# =====================================================================
class User:

    def __init__(self, user_id, username, role):
        if username.strip() == "":
            raise ValidationError("Username cannot be empty")
        if not isinstance(role, Role):
            raise ValidationError("Role must be a Role object")
        self.__user_id = user_id
        self.__username = username
        self.__role = role

    @property
    def user_id(self):
        return self.__user_id

    @property
    def username(self):
        return self.__username

    @property
    def role(self):
        return self.__role

    def get_details(self):
        return f"{self.__username} ({self.__role.role_name})"
