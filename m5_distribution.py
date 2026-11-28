"""
MEMBER 5: Customers and distribution          FILE: m5_distribution.py          TESTS: tests/test_m5.py

YOUR JOB:
    CUSTOMERS, the manager for sales and transfers, and the demo (main.py).

CLASSES IN THIS FILE (build in this order, top to bottom):
    1. Customer
    2. DistributionService

YOU NEED FROM OTHERS:
    - Sale and BranchTransfer from Member 4
    - InventoryService from Member 2
    - Everything from everyone for main.py
    (If it is not ready yet, write your class from the notes in its section and test it later.)

OTHERS NEED FROM YOU:
    - Member 4 needs your Customer class. Build it first, it is small.

WHAT TO EXPECT:
    Every class below has the same sections:
      WHAT IT IS / WHAT TO STORE / WHAT IT MUST DO / RULES     what you are building
      EXPECTED BEHAVIOUR                                       examples of how it should act when finished
      STEPS                                                    what to write, in order
      DONE WHEN                                                the tests that must pass
    When every class is done, all tests in tests/test_m5.py pass and there is no "# TODO" left.

HOW TO WORK:
    1. Go to the first class below. Read all its sections.
    2. Replace each "# TODO" with code, following the STEPS. Copy the pattern in README.md.
    3. Write its tests in tests/test_m5.py (the GIVEN / DO / EXPECT notes tell you what) and run them.
    4. Commit. Then do the next class.
"""

# Import what you need from other members' files, for example:
# from m4_stockout import Sale, BranchTransfer
# from m2_warehouse import InventoryService
# (Add the import only when you use the class. If Python complains about a circular import, import inside the method.)

from datetime import date

from errors import ValidationError

# =====================================================================
# Customer      (build round 1)
# =====================================================================
class Customer:
    """
    WHAT IT IS:
        A person or company that buys paint.

    WHAT TO STORE (make them private):
        customer_id    - unique number
        customer_name  - name
        phone_number   - phone
        address        - address

    WHAT IT MUST DO (methods):
        get_details()                          - return the info as text
        update_contact(phone_number, address)  - change phone and address

    RULES (raise an error if broken):
        - no field can be empty

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        c = Customer("C1", "Mukasa", "+256700000000", "Kampala")
        c.get_details()    ->  one line with the name, phone and address
        c.update_contact("+256711111111", "Entebbe")   ->  phone and address changed
        Customer("C1", "", "+256...", "Kampala")      ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: customer_name, phone_number and address cannot be empty (ValidationError).
        2. Store as private attributes and add properties.
        3. get_details(): one line of text.
        4. update_contact(): check both new values are not empty, then replace them.

    DONE WHEN:
        tests/test_m5.py: test_customer_valid_and_invalid all pass
    """

    def __init__(self, customer_id, customer_name, phone_number, address):
        if not isinstance(customer_id, str) or customer_id.strip() == "":
            raise ValidationError("Customer ID cannot be empty")
        if not isinstance(customer_name, str) or customer_name.strip() == "":
            raise ValidationError("Customer name cannot be empty")
        if not isinstance(phone_number, str) or phone_number.strip() == "":
            raise ValidationError("Phone number cannot be empty")
        if not isinstance(address, str) or address.strip() == "":
            raise ValidationError("Address cannot be empty")

        self.__customer_id = customer_id
        self.__customer_name = customer_name
        self.__phone_number = phone_number
        self.__address = address

    @property
    def customer_id(self):
        return self.__customer_id

    @property
    def customer_name(self):
        return self.__customer_name

    @property
    def phone_number(self):
        return self.__phone_number

    @property
    def address(self):
        return self.__address

    def get_details(self):
        return f"{self.__customer_name}, {self.__phone_number}, {self.__address}"

    def update_contact(self, phone_number, address):
        if not isinstance(phone_number, str) or phone_number.strip() == "":
            raise ValidationError("Phone number cannot be empty")
        if not isinstance(address, str) or address.strip() == "":
            raise ValidationError("Address cannot be empty")

        self.__phone_number = phone_number
        self.__address = address

# =====================================================================
# DistributionService      (build round 5)
# =====================================================================
class DistributionService:
    """
    WHAT IT IS:
        The manager for sales and branch transfers. It treats every StockOut the same way.

    WHAT IT KEEPS:
        - the InventoryService it was given
        - a dictionary of customers
        - a list of processed stock-outs
        - a counter for ids (SO-001, SO-002...)

    WHAT IT MUST DO (methods):
        add_customer(customer)                              - store a customer
        create_sale(customer, authorized_by, lines)         - make a Sale from (product, quantity, price) lines
        create_transfer(destination, authorized_by, lines)  - make a BranchTransfer
        process(stock_out)                                  - call stock_out.process(...)
        process_all(stock_outs)                             - process a mixed list of sales and transfers in ONE loop
        total_revenue()                                     - add up get_total_value() of all processed

    RULES:
        - do NOT check 'is it a Sale?' with isinstance. Just call process() and let each class do its own thing (this is polymorphism)

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        dist = DistributionService(inventory_service)
        sale = dist.create_sale(customer, "Amina", [(product, 200, 1500)])
        transfer = dist.create_transfer("Kireka", "Amina", [(product, 300)])
        dist.process_all([sale, transfer])   ->  stock goes down by 500 (one loop, two different types)
        dist.total_revenue()                 ->  300000  (the transfer adds nothing)
        a sale of more than we have          ->  raises InsufficientStockError

    STEPS (do them in this order):
        1. __init__(inventory_service): keep the inventory service, an empty dictionary of customers, an empty list of processed stock-outs and a counter for ids.
        2. add_customer(): store by customer_id.
        3. create_sale(customer, authorized_by, lines): make an id (SO-001...), create a Sale, call add_item for each (product, quantity, price) line, and return it (do NOT process it yet).
        4. create_transfer(destination, authorized_by, lines): the same with BranchTransfer and (product, quantity) lines.
        5. process(stock_out): call stock_out.process(self.__inventory_service), then add it to the processed list.
        6. process_all(stock_outs): loop and call self.process() on each. Do NOT use isinstance. Let each class do its own process().
        7. total_revenue(): add up get_total_value() of the processed stock-outs.

    DONE WHEN:
        tests/test_m5.py: test_create_sale_through_service, test_process_all_polymorphism, test_total_revenue_ignores_transfers all pass
    """

    def __init__(self, inventory_service):
        self.__inventory_service = inventory_service
        self.__customers = {}
        self.__processed_stock_outs = []
        self.__stock_out_counter = 0

    def add_customer(self, customer):
        self.__customers[customer.customer_id] = customer

    def create_sale(self, customer, authorized_by, lines):
        from m4_stockout import Sale

        sale = Sale(self.__next_stock_out_id(), date.today(), authorized_by, customer)
        for product, quantity, price in lines:
            sale.add_item(product, quantity, price)
        return sale

    def create_transfer(self, destination, authorized_by, lines):
        from m4_stockout import BranchTransfer

        transfer = BranchTransfer(
            self.__next_stock_out_id(), date.today(), authorized_by, destination
        )
        for product, quantity in lines:
            transfer.add_item(product, quantity)
        return transfer

    def process(self, stock_out):
        stock_out.process(self.__inventory_service)
        self.__processed_stock_outs.append(stock_out)
        return stock_out

    def process_all(self, stock_outs):
        processed = []
        for stock_out in stock_outs:
            processed.append(self.process(stock_out))
        return processed

    def total_revenue(self):
        return sum(stock_out.get_total_value() for stock_out in self.__processed_stock_outs)

    def __next_stock_out_id(self):
        self.__stock_out_counter += 1
        return f"SO-{self.__stock_out_counter:03d}"
