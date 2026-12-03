
from errors import ValidationError, IllegalStateError


class Supplier:

    def __init__(self, supplier_id, supplier_name, country, contact_number):
        for value in (supplier_name, country, contact_number):
            if str(value).strip() == "":
                raise ValidationError("Supplier name, country and contact cannot be empty")
        self.__supplier_id = supplier_id
        self.__supplier_name = supplier_name
        self.__country = country
        self.__contact_number = contact_number

    @property
    def supplier_id(self):
        return self.__supplier_id



    @property
    def supplier_name(self):
        return self.__supplier_name

    @property
    def country(self):
        return self.__country

    @property
    def contact_number(self):
        return self.__contact_number

    def get_details(self):
        return f"{self.__supplier_name} ({self.__country}), contact {self.__contact_number}"

    def update_contact(self, new_number):
        if str(new_number).strip() == "":
            raise ValidationError("Contact number cannot be empty")
        self.__contact_number = new_number


class RequisitionItem:

    def __init__(self, product, quantity_requested, unit_price):
        self.__check_quantity(quantity_requested)
        if unit_price < 0:
            raise ValidationError("Price cannot be negative")
        self.__product = product
        self.__quantity_requested = quantity_requested
        self.__unit_price = unit_price

    @staticmethod
    def __check_quantity(quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValidationError("Quantity must be a whole number more than 0")

    @property
    def product(self):
        return self.__product

    @property
    def quantity_requested(self):
        return self.__quantity_requested

    @property
    def unit_price(self):
        return self.__unit_price

    def get_line_total(self):
        return self.__quantity_requested * self.__unit_price

    def update_quantity(self, new_quantity):
        self.__check_quantity(new_quantity)
        self.__quantity_requested = new_quantity


class Requisition:
    """Status order: Draft -> Submitted -> Approved (or Cancelled)."""

    def __init__(self, requisition_id, supplier, prepared_by, date_requested):
        if str(prepared_by).strip() == "":
            raise ValidationError("Prepared by cannot be empty")
        self.__requisition_id = requisition_id
        self.__supplier = supplier
        self.__prepared_by = prepared_by
        self.__date_requested = date_requested
        self.__status = "Draft"
        self.__items = []

    @property
    def requisition_id(self):
        return self.__requisition_id

    @property
    def supplier(self):
        return self.__supplier

    @property
    def prepared_by(self):
        return self.__prepared_by

    @property
    def date_requested(self):
        return self.__date_requested

    @property
    def status(self):
        return self.__status

    @property
    def items(self):
        return list(self.__items)          # a copy, so outside code cannot change our list

    def find_item(self, product):
        for item in self.__items:
            if item.product.product_code == product.product_code:
                return item
        return None

    def add_item(self, product, quantity, unit_price):
        if self.__status != "Draft":
            raise IllegalStateError("Items can only be added while the requisition is Draft")
        if self.find_item(product) is not None:
            raise ValidationError(f"{product.product_name} is already on this requisition")
        item = RequisitionItem(product, quantity, unit_price)
        self.__items.append(item)
        return item

    def submit(self):
        if self.__status != "Draft":
            raise IllegalStateError("Only a Draft requisition can be submitted")
        if len(self.__items) == 0:
            raise IllegalStateError("Add at least one item before submitting")
        self.__status = "Submitted"

    def approve(self):
        if self.__status != "Submitted":
            raise IllegalStateError("Only a Submitted requisition can be approved")
        self.__status = "Approved"

    def cancel(self):
        if self.__status in ("Approved", "Cancelled"):
            raise IllegalStateError(f"A {self.__status} requisition cannot be cancelled")
        self.__status = "Cancelled"

    def get_total_cost(self):
        return sum(item.get_line_total() for item in self.__items)


class ProcurementService:

    def __init__(self):
        self.__suppliers = {}
        self.__requisitions = {}

    def add_supplier(self, supplier):
        if supplier.supplier_id in self.__suppliers:
            raise ValidationError(f"Supplier {supplier.supplier_id} already exists")
        self.__suppliers[supplier.supplier_id] = supplier

    def list_suppliers(self):
        return list(self.__suppliers.values())

    def create_requisition(self, supplier, prepared_by, date_requested=None):
        from datetime import date
        if supplier.supplier_id not in self.__suppliers:
            raise ValidationError("Add the supplier first")
        requisition_id = f"REQ-{len(self.__requisitions) + 1:03d}"
        requisition = Requisition(requisition_id, supplier, prepared_by, date_requested or date.today())
        self.__requisitions[requisition_id] = requisition
        return requisition

    def get_requisition(self, requisition_id):
        if requisition_id not in self.__requisitions:
            raise ValidationError(f"Requisition {requisition_id} not found")
        return self.__requisitions[requisition_id]

    def list_requisitions(self):
        return list(self.__requisitions.values())
