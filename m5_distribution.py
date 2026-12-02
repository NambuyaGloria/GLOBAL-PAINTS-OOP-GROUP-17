from datetime import date

from errors import ValidationError
from m4_stockout import Sale, BranchTransfer


class Customer:

    def __init__(self, customer_id, customer_name, phone_number, address):
        for value in (customer_name, phone_number, address):
            if str(value).strip() == "":
                raise ValidationError("Customer name, phone and address cannot be empty")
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
        if str(phone_number).strip() == "" or str(address).strip() == "":
            raise ValidationError("Phone and address cannot be empty")
        self.__phone_number = phone_number
        self.__address = address


class DistributionService:

    def __init__(self, inventory_service):
        self.__inventory = inventory_service
        self.__customers = {}
        self.__stock_outs = {}          # every sale/transfer created, by id
        self.__processed = []           # only the ones already processed

    def add_customer(self, customer):
        if customer.customer_id in self.__customers:
            raise ValidationError(f"Customer {customer.customer_id} already exists")
        self.__customers[customer.customer_id] = customer

    def list_customers(self):
        return list(self.__customers.values())

    def __next_id(self):
        return f"SO-{len(self.__stock_outs) + 1:03d}"

    def create_sale(self, customer, authorized_by, lines):
        """lines = [(product, quantity, price), ...]"""
        if customer.customer_id not in self.__customers:
            raise ValidationError("Add the customer first")
        sale = Sale(self.__next_id(), date.today(), authorized_by, customer)
        for product, quantity, price in lines:
            sale.add_item(product, quantity, price)
        self.__stock_outs[sale.stock_out_id] = sale
        return sale

    def create_transfer(self, destination, authorized_by, lines):
        """lines = [(product, quantity), ...]"""
        transfer = BranchTransfer(self.__next_id(), date.today(), authorized_by, destination)
        for product, quantity in lines:
            transfer.add_item(product, quantity)
        self.__stock_outs[transfer.stock_out_id] = transfer
        return transfer

    def get_stock_out(self, stock_out_id):
        if stock_out_id not in self.__stock_outs:
            raise ValidationError(f"{stock_out_id} not found")
        return self.__stock_outs[stock_out_id]

    def list_stock_outs(self):
        return list(self.__stock_outs.values())

    def process(self, stock_out):
        stock_out.process(self.__inventory)       # each class does its own process()
        self.__processed.append(stock_out)

    def process_all(self, stock_outs):
        for stock_out in stock_outs:              # one loop, no isinstance
            self.process(stock_out)

    def total_revenue(self):
        return sum(s.get_total_value() for s in self.__processed)
