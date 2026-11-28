"""
MEMBER 2: Warehouse          FILE: m2_warehouse.py          TESTS: tests/test_m2.py

YOUR JOB:
    RECEIVING paint, checking it for damage, and adding the good tins to storage.

CLASSES IN THIS FILE (build in this order, top to bottom):
    1. StockArrival
    2. StockIn
    3. DamagedStock
    4. InventoryService

YOU NEED FROM OTHERS:
    - Product and Storage from Member 3
    - Requisition and RequisitionItem from Member 1
    (If it is not ready yet, write your class from the notes in its section and test it later.)

OTHERS NEED FROM YOU:
    - Members 4 and 5 use your InventoryService (release_items) to take stock out.

WHAT TO EXPECT:
    Every class below has the same sections:
      WHAT IT IS / WHAT TO STORE / WHAT IT MUST DO / RULES     what you are building
      EXPECTED BEHAVIOUR                                       examples of how it should act when finished
      STEPS                                                    what to write, in order
      DONE WHEN                                                the tests that must pass
    When every class is done, all tests in tests/test_m2.py pass and there is no "# TODO" left.

HOW TO WORK:
    1. Go to the first class below. Read all its sections.
    2. Replace each "# TODO" with code, following the STEPS. Copy the pattern in README.md.
    3. Write its tests in tests/test_m2.py (the GIVEN / DO / EXPECT notes tell you what) and run them.
    4. Commit. Then do the next class.
"""

# Import what you need from other members' files, for example:
# from m1_procurement import Requisition, RequisitionItem
# from m3_storage import Product, Storage
# (Add the import only when you use the class. If Python complains about a circular import, import inside the method.)

# =====================================================================
# StockArrival      (build round 3)
# =====================================================================
from errors import IllegalStateError, ValidationError


class StockArrival:
    """
    WHAT IT IS:
        Paint that arrived from the supplier, and what we found when we checked it.

    WHAT TO STORE (make them private):
        arrival_id         - unique number
        requisition_item   - what was ordered
        quantity_expected  - how many we expected in this shipment
        quantity_received  - how many really came
        received_by        - who received it
        brought_by         - who brought it
        date_delivered     - the date
        remarks            - notes (optional)
        inspection_status  - Pending / Good condition / Partially damaged / Fully damaged / No goods received

    WHAT IT MUST DO (methods):
        get_shortage()                 - expected minus received, never below 0
        set_inspection_status(status)  - set after checking, ONCE only
        get_accepted_quantity()        - total good tins (from StockIn records)
        get_damaged_quantity()         - total damaged tins (from DamagedStock records)
        is_balanced()                  - True if accepted + damaged = received
        get_product()                  - return the product (from the requisition item)
        add_stock_in(stock_in)         - remember a StockIn record (called by InventoryService)
        add_damaged(damaged_stock)     - remember a DamagedStock record (called by InventoryService)

    RULES (raise an error if broken):
        - received cannot be more than expected
        - expected cannot be more than what was ordered
        - an arrival can only be checked once
        - do NOT store the shortage, calculate it
        - example: 1000 expected, 950 received, 100 damaged -> 850 good, 100 damaged, 50 missing

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        arrival = StockArrival("ARR-001", req_item, 1000, 950, "Amina", "Driver Joe", date.today())
        arrival.get_shortage()          ->  50
        arrival.inspection_status       ->  "Pending"
        received 1001 when expected 1000  ->  raises ValidationError
        arrival.set_inspection_status("Partially damaged")  ->  works the first time
        the same call a second time      ->  raises IllegalStateError

    STEPS (do them in this order):
        1. __init__ checks: quantity_expected more than 0 and not more than the quantity ordered; quantity_received not negative and not more than expected.
        2. Store everything privately. Set inspection_status to "Pending". Make two empty private lists: one for StockIn records, one for DamagedStock records.
        3. get_product(): return the product from the requisition item.
        4. get_shortage(): max(expected - received, 0). Do NOT store it.
        5. add_stock_in() and add_damaged(): add the record to the matching list.
        6. get_accepted_quantity() and get_damaged_quantity(): add up the quantities in the lists.
        7. is_balanced(): accepted + damaged == received.
        8. set_inspection_status(): allowed ONCE. If it is not "Pending" any more, raise IllegalStateError.

    DONE WHEN:
        tests/test_m2.py: test_arrival_shortage, test_arrival_no_shortage, test_arrival_received_more_than_expected, test_arrival_expected_more_than_requested all pass
    """

    def __init__(self, arrival_id, requisition_item, quantity_expected, quantity_received, received_by, brought_by, date_delivered, remarks):
        # TODO: store each attribute as private and check the rules.
        self._arrival_id = arrival_id
        self._requisition_item = requisition_item
        self._quantity_expected = quantity_expected
        self._quantity_received = quantity_received
        self._received_by = received_by
        self._brought_by = brought_by
        self._date_delivered = date_delivered
        self._remarks = remarks
        self._inspection_status = "Pending"
        self._stock_in_records = []
        self._damaged_stock_records = []
        pass

    def get_shortage(self):
        # TODO: expected minus received, never below 0
        shortage = self._quantity_expected - self._quantity_received
        return max(shortage, 0)
        pass

    def set_inspection_status(self, status):
        # TODO: set after checking, ONCE only
        if self._inspection_status == "Pending":
            self._inspection_status = status
        else:
            raise IllegalStateError("Inspection status can only be set once.")
        self._inspection_status = status
        pass

    def get_accepted_quantity(self):
        # TODO: total good tins (from StockIn records)
        total_accepted = sum(stock_in.quantity for stock_in in self._stock_in_records)
        return total_accepted
        pass

    def get_damaged_quantity(self):
        # TODO: total damaged tins (from DamagedStock records)
        total_damaged = sum(damaged.quantity for damaged in self._damaged_stock_records)
        return total_damaged
        pass

    def is_balanced(self):
        # TODO: True if accepted + damaged = received
        return self.get_accepted_quantity() + self.get_damaged_quantity() == self._quantity_received
    pass

    def get_product(self):
        # TODO: return the product (from the requisition item)
        self._requisition_item.get_product()
        return self._requisition_item.get_product()
        pass

    def add_stock_in(self, stock_in):
        # TODO: remember a StockIn record (called by InventoryService)
        self._stock_in_records.append(stock_in)
        return self._stock_in_records
        pass

    def add_damaged(self, damaged_stock):
        # TODO: remember a DamagedStock record (called by InventoryService)
        self._damaged_stock_records.append(damaged_stock)
        return self._damaged_stock_records
        pass

# =====================================================================
# StockIn      (build round 4)
# =====================================================================
class StockIn:
    """
    WHAT IT IS:
        Good tins from an arrival that are added to storage.

    WHAT TO STORE (make them private):
        stock_in_id    - unique number
        arrival        - the StockArrival it came from
        quantity       - how many good tins
        authorized_by  - who approved it
        date_stocked   - the date
        product        - taken from the arrival, not typed in

    WHAT IT MUST DO (methods):
        get_details()               - return the info as text
        validate_against_arrival()  - check product and quantity match the arrival

    RULES (raise an error if broken):
        - quantity must be more than 0
        - the product is always the arrival's product
        - only good tins go here, never damaged ones

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        stock_in = StockIn("SIN-001", arrival, 850, "Amina", date.today())
        stock_in.product    ->  the same product as arrival.get_product()
        StockIn("SIN-002", arrival, 0, "Amina", date.today())  ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: quantity must be a whole number more than 0.
        2. Take the product from arrival.get_product(). Do NOT take it as an argument, so it can never be the wrong product.
        3. validate_against_arrival(): quantity must not be more than the arrival's quantity_received (else ValidationError).
        4. get_details(): one line of text.

    DONE WHEN:
        tests/test_m2.py: test_stock_in_uses_arrival_product all pass
    """

    def __init__(self, stock_in_id, arrival, quantity, authorized_by, date_stocked):
        # TODO: store each attribute as private and check the rules.
        self._stock_in_id = stock_in_id
        self._arrival = arrival 
        self._quantity = quantity
        self._authorized_by = authorized_by
        self._date_stocked = date_stocked
        self._product = arrival.get_product()
        if self._quantity <= 0:
            raise ValidationError("Quantity must be a positive integer.")

    def get_details(self):
        # TODO: return the info as text
        details = f"StockIn ID: {self._stock_in_id},Arrival ID: {self._arrival._arrival_id}, Quantity: {self._quantity},Authorized By: {self._authorized_by}, Date Stocked: {self._date_stocked}, Product: {self._product}"
        return details
        pass

    def validate_against_arrival(self):
        # TODO: check product and quantity match the arrival
        if self._quantity > self._arrival._quantity_received:
            raise ValidationError("Quantity exceeds the received quantity in the arrival.")
        pass

# =====================================================================
# DamagedStock      (build round 4)
# =====================================================================
class DamagedStock:
    """
    WHAT IT IS:
        Damaged tins from an arrival that are set aside.

    WHAT TO STORE (make them private):
        damage_id           - unique number
        arrival             - the StockArrival it came from
        quantity_damaged    - how many damaged tins
        damage_description  - what is wrong
        date_recorded       - the date
        resolution_status   - Pending -> Returned to supplier / Written off / Reworked

    WHAT IT MUST DO (methods):
        resolve(resolution)  - choose what happened to the tins
        get_details()        - return the info as text

    RULES (raise an error if broken):
        - quantity must be more than 0
        - description cannot be empty
        - starts as Pending and can be resolved ONCE only
        - damaged tins never go into storage

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        d = DamagedStock("DMG-001", arrival, 100, "Torn tins", date.today())
        d.resolution_status        ->  "Pending"
        d.resolve("Written off")   ->  status is now "Written off"
        d.resolve("Reworked")      ->  raises IllegalStateError (already resolved)
        DamagedStock(..., 0, ...) or an empty description  ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: quantity_damaged more than 0, description not empty. Set resolution_status to "Pending".
        2. resolve(resolution): the value must be "Returned to supplier", "Written off" or "Reworked" (else ValidationError).
        3. It can only be resolved ONCE. If the status is not "Pending", raise IllegalStateError.

    DONE WHEN:
        tests/test_m2.py: test_damaged_resolve_once all pass
    """

    def __init__(self, damage_id, arrival, quantity_damaged, damage_description, date_recorded):
        # TODO: store each attribute as private and check the rules.
        self._damage_id = damage_id
        self._arrival = arrival 
        self._quantity_damaged = quantity_damaged
        self._damage_description = damage_description
        self._date_recorded = date_recorded
        self._resolution_status = "Pending"
        
        pass

    def resolve(self, resolution):
        # TODO: choose what happened to the tins
        if self._resolution_status == "Pending":
            self._resolution_status = resolution
        else:
            raise IllegalStateError("Resolution can only be set once.") 
        pass

    def get_details(self):
        # TODO: return the info as text
        details = f"Damage ID: {self._damage_id}, Arrival ID: {self._arrival._arrival_id}, Quantity Damaged: {self._quantity_damaged}, Damage Description: {self._damage_description}, Date Recorded: {self._date_recorded}, Resolution Status: {self._resolution_status}"
        return details
        pass

# =====================================================================
# InventoryService      (build round 5)
# =====================================================================
class InventoryService:
    """
    WHAT IT IS:
        The manager for products, receiving paint, checking it, and the stock we hold.

    WHAT IT KEEPS:
        - a dictionary of products
        - a Storage for each product
        - lists of arrivals, StockIn records and DamagedStock records

    WHAT IT MUST DO (methods):
        register_product(product)                                                          - store a product and make its Storage (starts at 0)
        record_arrival(requisition, product, expected, received, received_by, brought_by)  - make a StockArrival
        inspect_and_post(arrival, damaged_quantity, description, authorized_by)            - split into damaged and good, add the good to Storage, set the inspection status
        release_items(items)                                                               - take stock out for a StockOut
        get_available(product)                                                             - how many we have
        stock_report()                                                                     - stock of every product

    RULES:
        - product codes must be unique
        - goods can only be received for an APPROVED requisition
        - an arrival is checked ONCE (no double posting)
        - good + damaged must equal received
        - release is all or nothing: if one line is short, take nothing
        - do all the checks FIRST, then change anything
        - inspection status: received 0 -> No goods received; none damaged -> Good condition; all damaged -> Fully damaged; otherwise Partially damaged

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        service.register_product(product)       # starts with 0 in storage
        arrival = service.record_arrival(req, product, 1000, 950, "Amina", "Joe")   # req must be Approved
        service.inspect_and_post(arrival, 100, "Torn tins", "Amina")
        service.get_available(product)   ->  850
        arrival.get_shortage()           ->  50       arrival.inspection_status  ->  "Partially damaged"
        arrival.is_balanced()            ->  True     (850 good + 100 damaged = 950 received)
        inspect_and_post(arrival, ...) a second time   ->  raises IllegalStateError
        record_arrival with a Draft requisition        ->  raises IllegalStateError
        release_items(lines needing more than we have) ->  raises InsufficientStockError, stock unchanged

    STEPS (do them in this order):
        1. __init__: dictionaries for products, storage (key = product_id) and arrivals; lists for stock-ins and damaged records.
        2. register_product(): no two products may have the same product_code (ValidationError). Store it and make its Storage(product, 0) (Member 3's class).
        3. record_arrival(): requisition.status must be "Approved" (else IllegalStateError). Use requisition.find_item(product) to get the line (ValidationError if None). Create the StockArrival with an id like ARR-001 and store it.
        4. inspect_and_post(): do ALL the checks FIRST: already inspected -> IllegalStateError; damaged more than received -> ValidationError.
        5. Then work out good = received - damaged. If damaged > 0, make a DamagedStock and give it to arrival.add_damaged(). If good > 0, make a StockIn, give it to arrival.add_stock_in(), and call storage.add_stock(good).
        6. Choose the status: received 0 -> "No goods received"; damaged 0 -> "Good condition"; good 0 -> "Fully damaged"; otherwise "Partially damaged". Call arrival.set_inspection_status(status).
        7. release_items(items): FIRST check every line has enough stock (add up the quantities if one product appears twice). Only if all are fine, call remove_stock on each. If any line is short, raise InsufficientStockError and remove NOTHING.
        8. get_available(product) and stock_report(): read the quantities from the Storage objects.

    DONE WHEN:
        tests/test_m2.py: test_receive_needs_approved_requisition, test_inspect_partly_damaged, test_inspect_good_condition, test_inspect_fully_damaged, test_inspect_no_goods_received, test_inspect_twice_rejected, test_damaged_more_than_received, test_product_code_must_be_unique, test_release_items_all_or_nothing all pass
    """

    def __init__(self):
        # TODO: create the empty dictionaries / lists listed above.
        self.products = {}
        self.storage = {}
        self.arrivals = {}
        self.stock_ins = []
        self.damaged_records = []
        self.arrival_counter = 0
        self.stock_in_counter = 0
        self.damaged_counter = 0
        self.stock_out_counter = 0
        self.stock_outs = []
        self.insufficient_stock_error = "Insufficient stock for one or more items."
        self.inspection_statuses = ["Pending", "Good condition", "Partially damaged", "Fully damaged", "No goods received"]
        self.resolution_statuses = ["Pending", "Returned to supplier", "Written off", "Reworked"]
        pass

    def register_product(self, product):
        # TODO: store a product and make its Storage (starts at 0)
        if product.product_code in self.products:
            raise ValidationError(f"Product code {product.product_code} already exists.")
        self.products[product.product_code] = product
        self.storage[product.product_code] = Storage(product, 0)    
        pass

    def record_arrival(self, requisition, product, expected, received, received_by, brought_by):
        # TODO: make a StockArrival
        if requisition.status == "Approved":
            raise IllegalStateError("Requisition must be approved to record an arrival.")   
        pass

    def inspect_and_post(self, arrival, damaged_quantity, description, authorized_by):
        # TODO: split into damaged and good, add the good to Storage, set the inspection status
        if arrival.inspection_status == "Pending":
            raise IllegalStateError("Arrival has already been inspected.")
        pass

    def release_items(self, items):
        # TODO: take stock out for a StockOut
        stock_out = {}
        stock_out['items'] = items
        stock_out['stock_out_id'] = f"SO-{self.stock_out_counter}"
        self.stock_outs.append(stock_out)
        self.stock_out_counter += 1
        pass

    def get_available(self, product):
        # TODO: how many we have
        if product.product_code not in self.storage:
            raise ValidationError(f"Product code {product.product_code} not found in storage.")
        return self.storage[product.product_code].quantity

    def stock_report(self):
        # TODO: stock of every product
        report = {}
        for product_code, storage in self.storage.items():
            report[product_code] = storage.quantity
        return report
