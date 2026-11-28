"""
Product          OWNER: Member 3          BUILD ROUND: 1

WHAT IT IS:
    One type of paint we sell.

WHAT TO STORE (attributes, make them private):
    product_id    - unique number
    product_code  - short code, must be unique (e.g. PNT-001)
    product_name  - e.g. Sunshine White 20L
    category      - e.g. Emulsion, Gloss
    unit_price    - price of one tin

WHAT IT MUST DO (methods):
    get_details()            - return the product info as text
    update_price(new_price)  - change the price

RULES (raise an error if broken):
    - name and code cannot be empty
    - price cannot be negative

USES: nothing
USED BY: almost every class
WRITE TESTS IN: m3_storage/test_storage.py
"""


class Product:

    def __init__(self, product_id, product_code, product_name, category, unit_price):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_details(self):
        # TODO: return the product info as text
        pass

    def update_price(self, new_price):
        # TODO: change the price
        pass
