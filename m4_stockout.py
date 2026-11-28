"""
MEMBER 4: Stock-out          FILE: m4_stockout.py          TESTS: tests/test_m4.py

YOUR JOB:
    Paint LEAVING Namanve: StockOut (the parent) and its two children, Sale and BranchTransfer.

CLASSES IN THIS FILE (build in this order, top to bottom):
    1. StockOutItem
    2. StockOut
    3. Sale
    4. BranchTransfer

YOU NEED FROM OTHERS:
    - Product from Member 3
    - Customer from Member 5 (a small class)
    - InventoryService from Member 2 (only to test process())
    (If it is not ready yet, write your class from the notes in its section and test it later.)

OTHERS NEED FROM YOU:
    - Member 5 uses Sale and BranchTransfer in the service.
    - Member 6 uses StockOut in Delivery.

WHAT TO EXPECT:
    Every class below has the same sections:
      WHAT IT IS / WHAT TO STORE / WHAT IT MUST DO / RULES     what you are building
      EXPECTED BEHAVIOUR                                       examples of how it should act when finished
      STEPS                                                    what to write, in order
      DONE WHEN                                                the tests that must pass
    When every class is done, all tests in tests/test_m4.py pass and there is no "# TODO" left.

HOW TO WORK:
    1. Go to the first class below. Read all its sections.
    2. Replace each "# TODO" with code, following the STEPS. Copy the pattern in README.md.
    3. Write its tests in tests/test_m4.py (the GIVEN / DO / EXPECT notes tell you what) and run them.
    4. Commit. Then do the next class.
"""
from abc import ABC, abstractmethod
from errors import IllegalStateError, ValidationError
from m5_distribution import Customer

# Import what you need from other members' files, for example:
# from m3_storage import Product
# from m5_distribution import Customer
# (Add the import only when you use the class. If Python complains about a circular import, import inside the method.)

# =====================================================================
# StockOutItem      (build round 2)
# =====================================================================
class StockOutItem:
    """
    WHAT IT IS:
        One line of paint going out: which product, how many, and the price.

    WHAT TO STORE (make them private):
        product     - a Product object
        quantity    - how many tins
        unit_price  - price per tin (sales only, otherwise None)

    WHAT IT MUST DO (methods):
        get_line_total()  - quantity x price (0 if no price)

    RULES (raise an error if broken):
        - quantity must be more than 0
        - price cannot be negative

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        item = StockOutItem(product, 5, 200)
        item.get_line_total()                  ->  1000
        StockOutItem(product, 5, None).get_line_total()  ->  0
        StockOutItem(product, 0, 100)          ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: quantity must be more than 0. unit_price may be None (transfers), otherwise it cannot be negative.
        2. Store as private attributes and add properties.
        3. get_line_total(): quantity x price, or 0 if there is no price.

    DONE WHEN:
        tests/test_m4.py: test_item_line_total, test_item_zero_quantity all pass
    """

    def __init__(self, product, quantity, unit_price):
        self.__product = product
        self.__quantity = quantity
        self.__unit_price = unit_price

        # Check the rules
        if self.__quantity <= 0:
            raise ValidationError("Quantity must be more than 0")
        if self.__unit_price is not None and self.__unit_price < 0:
            raise ValidationError("Unit price cannot be negative")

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
        # TODO: quantity x price (0 if no price)
        if self.__unit_price is None:
            return 0
        return self.__quantity * self.__unit_price
# =====================================================================
# StockOut      (build round 3)
# =====================================================================
class StockOut(ABC):
    """
    WHAT IT IS:
        Paint leaving Namanve. This is the PARENT class. Every stock-out is either a Sale or a BranchTransfer, never just a StockOut.

    WHAT TO STORE (make them private):
        stock_out_id      - unique number
        transaction_date  - the date
        authorized_by     - who approved it
        items             - list of StockOutItem
        released          - False until process() is done

    WHAT IT MUST DO (methods):
        add_item(product, quantity, unit_price=None)  - add a line
        process(inventory_service)                    - ABSTRACT: take the stock out. Each child does it its own way
        get_total_value()                             - ABSTRACT: money value. Each child does it its own way
        is_released()                                 - True once processed
        get_items()                                   - return a COPY of the items list
        _check_can_process()                          - raise IllegalStateError if already released or there are no items
        _mark_released()                              - set released to True (the children call this at the end of process)

    RULES (raise an error if broken):
        - it cannot be created directly (it is abstract)
        - it needs at least 1 item before process()
        - process() can only run once
        - no items can be added after processing
        - if any line has too little stock, take nothing

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        StockOut("SO-1", date.today(), "Amina")   ->  raises TypeError (it is abstract, you cannot create it)
        sale = Sale(...)     sale.is_released()   ->  False
        sale.process(inventory)   ->  sale.is_released() is True
        sale.process(inventory) again          ->  raises IllegalStateError
        a sale with no items, then process()   ->  raises IllegalStateError

    STEPS (do them in this order):
        1. Put "from abc import ABC, abstractmethod" at the top of the file (already done) and write: class StockOut(ABC).
        2. __init__: store the id, date and authorized_by. Make a private empty list for the items and a private released flag set to False.
        3. add_item(): if already released raise IllegalStateError. Make a StockOutItem and add it to the list.
        4. get_items(): return a copy of the list. is_released(): return the flag.
        5. _check_can_process(): raise IllegalStateError if already released, or if there are no items.
        6. _mark_released(): set the flag to True. The children call it at the end of process().
        7. Mark process() and get_total_value() with @abstractmethod and leave the body as pass. The children must write them.

    DONE WHEN:
        tests/test_m4.py: test_stockout_cannot_be_created, test_process_reduces_stock, test_process_twice_rejected, test_process_without_items, test_process_too_much_stock all pass
    """

    def __init__(self, stock_out_id, transaction_date, authorized_by):
        self.__stock_out_id = stock_out_id
        self.__transaction_date = transaction_date
        self.__authorized_by = authorized_by
        self.__items = []
        self.__released = False
        # TODO: store each attribute as private and check the rules.
        pass

    def add_item(self, product, quantity, unit_price=None):
        if self.__released:
            raise IllegalStateError("Cannot add items after release")
        item = StockOutItem(product, quantity, unit_price)
        self.__items.append(item)
        # TODO: add a line to append the item to the private items list
        pass

    @abstractmethod
    def process(self, inventory_service):
        # TODO: ABSTRACT: take the stock out. Each child does it its own way
        pass

    @abstractmethod
    def get_total_value(self):
        # TODO: ABSTRACT: money value. Each child does it its own way
        pass

    def is_released(self):
        return self.__released

    def get_items(self):
        return self.__items.copy()

    def _check_can_process(self):
        if self.__released:
            raise IllegalStateError("Cannot process: already released")
        if not self.__items:
            raise IllegalStateError("Cannot process: no items")
        # TODO: raise IllegalStateError if already released or there are no items

    def _mark_released(self):
        self.__released = True
        return self.__released
        # TODO: set released to True (the children call this at the end of process)
        pass

# =====================================================================
# Sale      (build round 4)
# =====================================================================
class Sale(StockOut):
    """
    WHAT IT IS:
        Paint sold to a customer. A CHILD of StockOut.

    WHAT TO STORE (make them private):
        customer         - a Customer object
        (from StockOut)  - stock_out_id, transaction_date, authorized_by, items

    WHAT IT MUST DO (methods):
        process(inventory_service)               - take the stock out and mark it done
        get_total_value()                        - the money from the sale (sum of line totals)
        add_item(product, quantity, unit_price)  - same as the parent, but the price is REQUIRED

    RULES (raise an error if broken):
        - a sale must have a customer
        - every item must have a price
        - the price is fixed at the time of the sale

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        sale = Sale("SO-001", date.today(), "Amina", customer)
        sale.add_item(product, 5, 200);  sale.add_item(product2, 3, 50)
        sale.get_total_value()      ->  1150   (5 x 200 + 3 x 50)
        sale.add_item(product, 2)   ->  raises ValidationError (a sale needs a price)
        Sale("SO-002", date.today(), "Amina", None)   ->  raises ValidationError
        sale.process(inventory)     ->  stock in Storage goes down by 5 and 3

    STEPS (do them in this order):
        1. __init__: check the customer is a Customer, not None (ValidationError). Call super().__init__(stock_out_id, transaction_date, authorized_by) FIRST, then store the customer.
        2. add_item(): a price is REQUIRED (ValidationError if None). Then call super().add_item(...).
        3. process(): call self._check_can_process(), then inventory_service.release_items(self.get_items()), then self._mark_released().
        4. get_total_value(): add up get_line_total() of every item (money from the sale).

    DONE WHEN:
        tests/test_m4.py: test_sale_needs_customer, test_sale_item_needs_price, test_sale_total_value all pass
    """

    def __init__(self, stock_out_id, transaction_date, authorized_by, customer):
        super().__init__(stock_out_id, transaction_date, authorized_by)
        if not isinstance(customer, Customer):
            raise ValidationError("A sale must have a valid customer.")
        self.__customer = customer
        # TODO: store each attribute as private and check the rules.
        # TODO: call super().__init__(stock_out_id, transaction_date, authorized_by) first.


    def process(self, inventory_service):
        # TODO: take the stock out and mark it done
        self._check_can_process()
        inventory_service.release_items(self.get_items())
        self._mark_released()

    def get_total_value(self):
        # TODO: the money from the sale (sum of line totals)
        total_value = sum(item.get_line_total() for item in self.get_items())
        return total_value

    def add_item(self, product, quantity, unit_price=None):
        # TODO: same as the parent, but the price is REQUIRED
        if unit_price is None:
            raise ValidationError("A sale item must have a price.")
        super().add_item(product, quantity, unit_price)

# =====================================================================
# BranchTransfer      (build round 4)
# =====================================================================
class BranchTransfer(StockOut):
    """
    WHAT IT IS:
        Paint sent to our Kireka branch. NOT a sale. A CHILD of StockOut.

    WHAT TO STORE (make them private):
        destination_branch  - e.g. Kireka
        transfer_status     - Pending -> Dispatched -> Received
        received_by         - who received it at Kireka
        date_received       - the date
        (from StockOut)     - stock_out_id, transaction_date, authorized_by, items

    WHAT IT MUST DO (methods):
        process(inventory_service)                   - take the stock out and set status to Dispatched
        confirm_receipt(received_by, date_received)  - Dispatched -> Received
        get_total_value()                            - always 0 (a transfer is not revenue)

    RULES (raise an error if broken):
        - destination cannot be empty
        - receipt can only be confirmed after Dispatched
        - confirming receipt does NOT add stock at Namanve (Kireka is not tracked)

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        t = BranchTransfer("SO-002", date.today(), "Amina", "Kireka")
        t.transfer_status   ->  "Pending"
        t.add_item(product, 300);  t.process(inventory)   ->  status "Dispatched", stock down by 300
        t.get_total_value()   ->  0   (a transfer is not revenue)
        t.confirm_receipt("Kireka clerk", date.today())   ->  status "Received". Namanve stock does NOT change
        confirm_receipt before process()   ->  raises IllegalStateError

    STEPS (do them in this order):
        1. __init__: destination cannot be empty (ValidationError). Call super().__init__(...) first. Set transfer_status to "Pending".
        2. add_item(): ignore any price. Call super().add_item(product, quantity, None).
        3. process(): self._check_can_process(), release the items from inventory_service, self._mark_released(), then set transfer_status to "Dispatched".
        4. confirm_receipt(): only allowed when the status is "Dispatched" (else IllegalStateError). Save received_by and date_received, set the status to "Received". Do NOT touch Storage.
        5. get_total_value(): return 0, because a transfer is not revenue.

    DONE WHEN:
        tests/test_m4.py: test_transfer_total_value_is_zero, test_transfer_status_flow, test_confirm_before_dispatch, test_confirm_does_not_add_stock all pass
    """

    def __init__(self, stock_out_id, transaction_date, authorized_by, destination_branch):
        # TODO: store each attribute as private and check the rules.
        super().__init__(stock_out_id, transaction_date, authorized_by)
        if not destination_branch:
            raise ValidationError("Destination branch cannot be empty.")
        self.__destination_branch = destination_branch
        self.__transfer_status = "Pending"

    @property
    def transfer_status(self):
        return self.__transfer_status

    def add_item(self, product, quantity, unit_price=None):
        super().add_item(product, quantity, None)

    def process(self, inventory_service):
        # TODO: take the stock out and set status to Dispatched
        self._check_can_process()
        inventory_service.release_items(self.get_items())
        self._mark_released()
        self.__transfer_status = "Dispatched"

    def confirm_receipt(self, received_by, date_received):
        # TODO: Dispatched -> Received
        if self.__transfer_status != "Dispatched":
            raise IllegalStateError("Receipt can only be confirmed after dispatch.")
        self.__received_by = received_by
        self.__date_received = date_received
        self.__transfer_status = "Received"

    def get_total_value(self):
        # TODO: always 0 (a transfer is not revenue)
        return 0
