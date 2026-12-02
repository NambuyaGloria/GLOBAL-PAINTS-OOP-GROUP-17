from abc import ABC, abstractmethod

from errors import ValidationError, IllegalStateError


class StockOutItem:

    def __init__(self, product, quantity, unit_price=None):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValidationError("Quantity must be a whole number more than 0")
        if unit_price is not None and unit_price < 0:
            raise ValidationError("Price cannot be negative")
        self.__product = product
        self.__quantity = quantity
        self.__unit_price = unit_price

    @property
    def product(self):
        return self.__product

    @property
    def quantity(self):
        return self.__quantity

    @property
    def unit_price(self):
        return self.__unit_price

    def get_line_total(self):
        if self.__unit_price is None:
            return 0
        return self.__quantity * self.__unit_price


class StockOut(ABC):
    """Parent of Sale and BranchTransfer. You cannot create a StockOut directly."""

    def __init__(self, stock_out_id, transaction_date, authorized_by):
        if str(authorized_by).strip() == "":
            raise ValidationError("Authorized by cannot be empty")
        self.__stock_out_id = stock_out_id
        self.__transaction_date = transaction_date
        self.__authorized_by = authorized_by
        self.__items = []
        self.__released = False

    @property
    def stock_out_id(self):
        return self.__stock_out_id

    @property
    def transaction_date(self):
        return self.__transaction_date

    @property
    def authorized_by(self):
        return self.__authorized_by

    def add_item(self, product, quantity, unit_price=None):
        if self.__released:
            raise IllegalStateError("Items cannot be added after processing")
        item = StockOutItem(product, quantity, unit_price)
        self.__items.append(item)
        return item

    def get_items(self):
        return list(self.__items)

    def is_released(self):
        return self.__released

    # Helpers for the children
    def _check_can_process(self):
        if self.__released:
            raise IllegalStateError(f"{self.__stock_out_id} was already processed")
        if len(self.__items) == 0:
            raise IllegalStateError("Add at least one item before processing")

    def _mark_released(self):
        self.__released = True

    # Each child must do these in its own way.
    @abstractmethod
    def process(self, inventory_service):
        pass

    @abstractmethod
    def get_total_value(self):
        pass

    @abstractmethod
    def describe(self):
        pass


class Sale(StockOut):

    def __init__(self, stock_out_id, transaction_date, authorized_by, customer):
        super().__init__(stock_out_id, transaction_date, authorized_by)
        if customer is None:
            raise ValidationError("A sale must have a customer")
        self.__customer = customer

    @property
    def customer(self):
        return self.__customer

    def add_item(self, product, quantity, unit_price=None):
        if unit_price is None:
            raise ValidationError("A sale item needs a price")
        return super().add_item(product, quantity, unit_price)

    def process(self, inventory_service):
        self._check_can_process()
        inventory_service.release_items(self.get_items())    # all-or-nothing
        self._mark_released()

    def get_total_value(self):
        return sum(item.get_line_total() for item in self.get_items())

    def describe(self):
        status = "Released" if self.is_released() else "Not processed"
        return (f"{self.stock_out_id} SALE to {self.__customer.customer_name}: "
                f"UGX {self.get_total_value():,} [{status}]")


class BranchTransfer(StockOut):
    """Status order: Pending -> Dispatched -> Received."""

    def __init__(self, stock_out_id, transaction_date, authorized_by, destination_branch):
        super().__init__(stock_out_id, transaction_date, authorized_by)
        if str(destination_branch).strip() == "":
            raise ValidationError("Destination branch cannot be empty")
        self.__destination_branch = destination_branch
        self.__transfer_status = "Pending"
        self.__received_by = None
        self.__date_received = None

    @property
    def destination_branch(self):
        return self.__destination_branch

    @property
    def transfer_status(self):
        return self.__transfer_status

    @property
    def received_by(self):
        return self.__received_by

    @property
    def date_received(self):
        return self.__date_received

    def process(self, inventory_service):
        self._check_can_process()
        inventory_service.release_items(self.get_items())
        self._mark_released()
        self.__transfer_status = "Dispatched"

    def confirm_receipt(self, received_by, date_received):
        if self.__transfer_status != "Dispatched":
            raise IllegalStateError("Only a Dispatched transfer can be received")
        if str(received_by).strip() == "":
            raise ValidationError("Received by cannot be empty")
        self.__received_by = received_by
        self.__date_received = date_received
        self.__transfer_status = "Received"          # note: no stock is added at Namanve

    def get_total_value(self):
        return 0                                     # a transfer is not revenue

    def describe(self):
        return (f"{self.stock_out_id} TRANSFER to {self.__destination_branch}: "
                f"UGX 0 [{self.__transfer_status}]")
