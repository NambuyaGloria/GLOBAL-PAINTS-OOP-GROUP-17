from datetime import date

from errors import IllegalStateError, ValidationError, InsufficientStockError
from m3_storage import Storage



# StockArrival
class StockArrival:

    def __init__(self, arrival_id, requisition_item, quantity_expected, quantity_received,
                 received_by, brought_by, date_delivered, remarks=""):
        # Check everything first, then store.
        if quantity_expected <= 0:
            raise ValidationError("Expected quantity must be more than 0")
        if quantity_expected > requisition_item.quantity_requested:
            raise ValidationError("Expected quantity cannot be more than the quantity ordered")
        if quantity_received < 0:
            raise ValidationError("Received quantity cannot be negative")
        if quantity_received > quantity_expected:
            raise ValidationError("Received quantity cannot be more than expected")

        self.__arrival_id = arrival_id
        self.__requisition_item = requisition_item
        self.__quantity_expected = quantity_expected
        self.__quantity_received = quantity_received
        self.__received_by = received_by
        self.__brought_by = brought_by
        self.__date_delivered = date_delivered
        self.__remarks = remarks
        self.__inspection_status = "Pending"
        self.__stock_ins = []          # StockIn records for this arrival
        self.__damaged_records = []    # DamagedStock records for this arrival

    # Read-only properties (other classes use these instead of touching private attributes)
    @property
    def arrival_id(self):
        return self.__arrival_id

    @property
    def requisition_item(self):
        return self.__requisition_item

    @property
    def quantity_expected(self):
        return self.__quantity_expected

    @property
    def quantity_received(self):
        return self.__quantity_received

    @property
    def received_by(self):
        return self.__received_by

    @property
    def brought_by(self):
        return self.__brought_by

    @property
    def date_delivered(self):
        return self.__date_delivered

    @property
    def remarks(self):
        return self.__remarks

    @property
    def inspection_status(self):
        return self.__inspection_status

    def get_product(self):
        return self.__requisition_item.product

    def get_shortage(self):
        # Calculated, not stored.
        return max(self.__quantity_expected - self.__quantity_received, 0)

    def add_stock_in(self, stock_in):
        self.__stock_ins.append(stock_in)

    def add_damaged(self, damaged_stock):
        self.__damaged_records.append(damaged_stock)

    def get_accepted_quantity(self):
        return sum(s.quantity for s in self.__stock_ins)

    def get_damaged_quantity(self):
        return sum(d.quantity_damaged for d in self.__damaged_records)

    def is_balanced(self):
        return self.get_accepted_quantity() + self.get_damaged_quantity() == self.__quantity_received

    def set_inspection_status(self, status):
        if self.__inspection_status != "Pending":
            raise IllegalStateError("This arrival was already inspected")
        if status not in ("Good condition", "Partially damaged", "Fully damaged", "No goods received"):
            raise ValidationError("Invalid inspection status")
        self.__inspection_status = status



# StockIn
class StockIn:

    def __init__(self, stock_in_id, arrival, quantity, authorized_by, date_stocked):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValidationError("Quantity must be a whole number more than 0")
        self.__stock_in_id = stock_in_id
        self.__arrival = arrival
        self.__quantity = quantity
        self.__authorized_by = authorized_by
        self.__date_stocked = date_stocked
        self.__product = arrival.get_product()    # always the arrival's product

    @property
    def stock_in_id(self):
        return self.__stock_in_id

    @property
    def arrival(self):
        return self.__arrival

    @property
    def quantity(self):
        return self.__quantity

    @property
    def authorized_by(self):
        return self.__authorized_by

    @property
    def date_stocked(self):
        return self.__date_stocked

    @property
    def product(self):
        return self.__product

    def get_details(self):
        return (f"StockIn {self.__stock_in_id}: {self.__quantity} x {self.__product.product_name}, "
                f"arrival {self.__arrival.arrival_id}, authorized by {self.__authorized_by}, "
                f"date {self.__date_stocked}")

    def validate_against_arrival(self):
        if self.__quantity > self.__arrival.quantity_received:
            raise ValidationError("Quantity is more than the arrival received")
        if self.__product != self.__arrival.get_product():
            raise ValidationError("Product does not match the arrival")


# DamagedStock
class DamagedStock:

    def __init__(self, damage_id, arrival, quantity_damaged, damage_description, date_recorded):
        if not isinstance(quantity_damaged, int) or quantity_damaged <= 0:
            raise ValidationError("Damaged quantity must be a whole number more than 0")
        if damage_description.strip() == "":
            raise ValidationError("Damage description cannot be empty")
        self.__damage_id = damage_id
        self.__arrival = arrival
        self.__quantity_damaged = quantity_damaged
        self.__damage_description = damage_description
        self.__date_recorded = date_recorded
        self.__resolution_status = "Pending"

    @property
    def damage_id(self):
        return self.__damage_id

    @property
    def arrival(self):
        return self.__arrival

    @property
    def quantity_damaged(self):
        return self.__quantity_damaged

    @property
    def damage_description(self):
        return self.__damage_description

    @property
    def date_recorded(self):
        return self.__date_recorded

    @property
    def resolution_status(self):
        return self.__resolution_status

    def resolve(self, resolution):
        if self.__resolution_status != "Pending":
            raise IllegalStateError("This damage record was already resolved")
        if resolution not in ("Returned to supplier", "Written off", "Reworked"):
            raise ValidationError("Invalid resolution")
        self.__resolution_status = resolution

    def get_details(self):
        return (f"Damage {self.__damage_id}: {self.__quantity_damaged} damaged, "
                f"arrival {self.__arrival.arrival_id}, '{self.__damage_description}', "
                f"{self.__resolution_status}")


# =====================================================================
# InventoryService
# =====================================================================
class InventoryService:

    def __init__(self):
        self.__products = {}        # product_code -> Product
        self.__storage = {}         # product_code -> Storage
        self.__arrivals = {}        # arrival_id -> StockArrival
        self.__stock_ins = []
        self.__damaged_records = []

    def __get_storage(self, product):
        if product.product_code not in self.__storage:
            raise ValidationError(f"{product.product_name} is not registered")
        return self.__storage[product.product_code]

    def register_product(self, product):
        if product.product_code in self.__products:
            raise ValidationError(f"Product code {product.product_code} already exists")
        self.__products[product.product_code] = product
        self.__storage[product.product_code] = Storage(product, 0)

    def record_arrival(self, requisition, product, expected, received, received_by, brought_by):
        if requisition.status != "Approved":
            raise IllegalStateError("Goods can only be received for an Approved requisition")
        self.__get_storage(product)                    # the product must be registered
        item = requisition.find_item(product)
        if item is None:
            raise ValidationError(f"{product.product_name} is not on this requisition")
        arrival_id = f"ARR-{len(self.__arrivals) + 1:03d}"
        arrival = StockArrival(arrival_id, item, expected, received, received_by, brought_by, date.today())
        self.__arrivals[arrival_id] = arrival
        return arrival

    def inspect_and_post(self, arrival, damaged_quantity, description, authorized_by):
        # 1. Do ALL the checks first.
        if arrival.inspection_status != "Pending":
            raise IllegalStateError(f"{arrival.arrival_id} was already inspected")
        if not isinstance(damaged_quantity, int) or damaged_quantity < 0:
            raise ValidationError("Damaged quantity cannot be negative")
        if damaged_quantity > arrival.quantity_received:
            raise ValidationError("Damaged quantity cannot be more than received")

        storage = self.__get_storage(arrival.get_product())
        good = arrival.quantity_received - damaged_quantity

        # 2. Choose the status.
        if arrival.quantity_received == 0:
            status = "No goods received"
        elif damaged_quantity == 0:
            status = "Good condition"
        elif good == 0:
            status = "Fully damaged"
        else:
            status = "Partially damaged"

        # 3. Now change things.
        if damaged_quantity > 0:
            damage_id = f"DMG-{len(self.__damaged_records) + 1:03d}"
            damaged = DamagedStock(damage_id, arrival, damaged_quantity, description, date.today())
            arrival.add_damaged(damaged)
            self.__damaged_records.append(damaged)
        if good > 0:
            stock_in_id = f"SIN-{len(self.__stock_ins) + 1:03d}"
            stock_in = StockIn(stock_in_id, arrival, good, authorized_by, date.today())
            arrival.add_stock_in(stock_in)
            self.__stock_ins.append(stock_in)
            storage.add_stock(good)
        arrival.set_inspection_status(status)

    def release_items(self, items):
        # Add up what each product needs (one product can appear twice).
        needed = {}
        for item in items:
            code = item.product.product_code
            needed[code] = needed.get(code, 0) + item.quantity

        # Check EVERY product first. If one is short, take nothing.
        for code, quantity in needed.items():
            if code not in self.__storage:
                raise ValidationError(f"Product {code} is not registered")
            if quantity > self.__storage[code].get_quantity():
                raise InsufficientStockError(
                    f"Not enough stock of {code}: need {quantity}, have {self.__storage[code].get_quantity()}")

        # Only now take the stock out.
        for code, quantity in needed.items():
            self.__storage[code].remove_stock(quantity)

    def get_arrival(self, arrival_id):
        if arrival_id not in self.__arrivals:
            raise ValidationError(f"Arrival {arrival_id} not found")
        return self.__arrivals[arrival_id]

    def list_arrivals(self):
        return list(self.__arrivals.values())

    def list_products(self):
        return list(self.__products.values())

    def get_available(self, product):
        return self.__get_storage(product).get_quantity()

    def stock_report(self):
        return {code: storage.get_quantity() for code, storage in self.__storage.items()}
