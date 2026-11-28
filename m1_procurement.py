"""
MEMBER 1: Procurement          FILE: m1_procurement.py          TESTS: tests/test_m1.py

YOUR JOB:
    ORDERING paint: suppliers and orders (requisitions).

CLASSES IN THIS FILE (build in this order, top to bottom):
    1. Supplier
    2. RequisitionItem
    3. Requisition
    4. ProcurementService

YOU NEED FROM OTHERS:
    - Product from Member 3
    (If it is not ready yet, write your class from the notes in its section and test it later.)

OTHERS NEED FROM YOU:
    - Member 2 uses your Requisition and RequisitionItem to record arrivals.

WHAT TO EXPECT:
    Every class below has the same sections:
      WHAT IT IS / WHAT TO STORE / WHAT IT MUST DO / RULES     what you are building
      EXPECTED BEHAVIOUR                                       examples of how it should act when finished
      STEPS                                                    what to write, in order
      DONE WHEN                                                the tests that must pass
    When every class is done, all tests in tests/test_m1.py pass and there is no "# TODO" left.

HOW TO WORK:
    1. Go to the first class below. Read all its sections.
    2. Replace each "# TODO" with code, following the STEPS. Copy the pattern in README.md.
    3. Write its tests in tests/test_m1.py (the GIVEN / DO / EXPECT notes tell you what) and run them.
    4. Commit. Then do the next class.
"""

# Import what you need from other members' files, for example:
# from m3_storage import Product
# (Add the import only when you use the class. If Python complains about a circular import, import inside the method.)

# =====================================================================
# Supplier      (build round 1)
# =====================================================================
class Supplier:
    """
    WHAT IT IS:
        A company abroad that we buy paint from.

    WHAT TO STORE (make them private):
        supplier_id     - unique number
        supplier_name   - company name
        country         - where they are
        contact_number  - phone number

    WHAT IT MUST DO (methods):
        get_details()               - return the info as text
        update_contact(new_number)  - change the phone number

    RULES (raise an error if broken):
        - no field can be empty

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        s = Supplier("S1", "Akzo Nobel", "Kenya", "+254700000000")
        s.supplier_name                    ->  "Akzo Nobel"
        s.update_contact("+254711111111")    ->  the contact number is now +254711111111
        Supplier("S1", "", "Kenya", "+254...")   ->  raises ValidationError

    STEPS (do them in this order):
        1. Write __init__: check that supplier_name, country and contact_number are not empty (raise ValidationError).
        2. Store all four values as private attributes.
        3. Add a read-only property for each one.
        4. get_details(): return one line of text with the name, country and number.
        5. update_contact(): check the new number is not empty, then replace it.

    DONE WHEN:
        tests/test_m1.py: test_supplier_valid, test_supplier_empty_name, test_supplier_update_contact all pass
    """

    def __init__(self, supplier_id, supplier_name, country, contact_number):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_details(self):
        # TODO: return the info as text
        pass

    def update_contact(self, new_number):
        # TODO: change the phone number
        pass

# =====================================================================
# RequisitionItem      (build round 2)
# =====================================================================
class RequisitionItem:
    """
    WHAT IT IS:
        One line on an order: which product and how many.

    WHAT TO STORE (make them private):
        product             - a Product object
        quantity_requested  - how many tins we ask for
        unit_price          - price per tin

    WHAT IT MUST DO (methods):
        get_line_total()               - quantity x price
        update_quantity(new_quantity)  - change the quantity

    RULES (raise an error if broken):
        - quantity must be a whole number more than 0
        - price cannot be negative

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        item = RequisitionItem(product, 10, 150000)
        item.get_line_total()    ->  1500000
        item.update_quantity(20)  ->  quantity_requested is now 20
        RequisitionItem(product, 0, 100)    ->  raises ValidationError

    STEPS (do them in this order):
        1. Write __init__: quantity_requested must be a whole number more than 0, unit_price cannot be negative.
        2. Store the three values as private attributes and add properties.
        3. get_line_total(): quantity_requested x unit_price.
        4. update_quantity(): same check as __init__, then replace the quantity.

    DONE WHEN:
        tests/test_m1.py: test_requisition_item_line_total, test_requisition_item_zero_quantity all pass
    """

    def __init__(self, product, quantity_requested, unit_price):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_line_total(self):
        # TODO: quantity x price
        pass

    def update_quantity(self, new_quantity):
        # TODO: change the quantity
        pass

# =====================================================================
# Requisition      (build round 3)
# =====================================================================
class Requisition:
    """
    WHAT IT IS:
        An order sent to ONE supplier. It holds a list of RequisitionItems (it owns them).

    WHAT TO STORE (make them private):
        requisition_id  - unique number
        supplier        - a Supplier object
        prepared_by     - name of the person
        date_requested  - the date
        status          - Draft -> Submitted -> Approved (or Cancelled)
        items           - list of RequisitionItem

    WHAT IT MUST DO (methods):
        add_item(product, quantity, unit_price)  - add a line to the order
        submit()                                 - Draft -> Submitted
        approve()                                - Submitted -> Approved
        cancel()                                 - cancel the order
        get_total_cost()                         - add up all the lines
        find_item(product)                       - return the RequisitionItem for that product, or None

    RULES (raise an error if broken):
        - a new requisition starts as Draft
        - items can only be added while it is Draft
        - it needs at least 1 item before submit()
        - the same product cannot be added twice
        - status must follow the order above, otherwise raise IllegalStateError

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        req = Requisition("REQ-001", supplier, "Paula", date.today())
        req.status                       ->  "Draft"
        req.add_item(product, 10, 150000)   ->  1 item. req.get_total_cost() is 1500000
        req.submit()                     ->  status "Submitted".   req.approve()  ->  "Approved"
        req.add_item(...) after submit   ->  raises IllegalStateError
        empty_req.submit()               ->  raises IllegalStateError (no items)
        req.approve() before submit      ->  raises IllegalStateError
        req.add_item(same product again) ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: store the id, supplier, prepared_by and date. Set the status to "Draft" and make an empty private list for the items.
        2. Add properties. The items property must return a COPY (for example tuple(self.__items)) so outside code cannot change the list.
        3. find_item(product): loop over the items and return the one with that product, or None.
        4. add_item(): only allowed in Draft (else IllegalStateError). Reject a product that is already on the order (ValidationError). Make a RequisitionItem and add it to the list.
        5. submit(): needs at least 1 item (else IllegalStateError). Draft -> Submitted.
        6. approve(): Submitted -> Approved. cancel(): allowed until Approved. Any wrong order raises IllegalStateError.
        7. get_total_cost(): add up get_line_total() of every item.

    DONE WHEN:
        tests/test_m1.py: test_requisition_starts_as_draft, test_requisition_add_items, test_requisition_duplicate_product, test_requisition_submit_without_items, test_requisition_status_order, test_requisition_approve_before_submit, test_requisition_no_items_after_submit all pass
    """

    def __init__(self, requisition_id, supplier, prepared_by, date_requested):
        # TODO: store each attribute as private and check the rules.
        pass

    def add_item(self, product, quantity, unit_price):
        # TODO: add a line to the order
        pass

    def submit(self):
        # TODO: Draft -> Submitted
        pass

    def approve(self):
        # TODO: Submitted -> Approved
        pass

    def cancel(self):
        # TODO: cancel the order
        pass

    def get_total_cost(self):
        # TODO: add up all the lines
        pass

    def find_item(self, product):
        # TODO: return the RequisitionItem for that product, or None
        pass

# =====================================================================
# ProcurementService      (build round 5)
# =====================================================================
class ProcurementService:
    """
    WHAT IT IS:
        The manager for suppliers and orders.

    WHAT IT KEEPS:
        - a dictionary of suppliers
        - a dictionary of requisitions

    WHAT IT MUST DO (methods):
        add_supplier(supplier)                     - store a supplier
        create_requisition(supplier, prepared_by)  - make a new Draft requisition with an id like REQ-001
        get_requisition(requisition_id)            - find one
        list_requisitions()                        - return all

    RULES:
        - the supplier must already be stored
        - ids are made by the service, nobody types them

    EXPECTED BEHAVIOUR (when you are finished, this is what it should do):
        service.add_supplier(supplier)
        req = service.create_requisition(supplier, "Paula")   ->  req.requisition_id is "REQ-001", status "Draft"
        service.get_requisition("REQ-001")   ->  the same requisition
        create_requisition(a supplier that was NOT added)  ->  raises ValidationError

    STEPS (do them in this order):
        1. __init__: make two empty dictionaries, one for suppliers and one for requisitions.
        2. add_supplier(supplier): store it using its supplier_id as the key.
        3. create_requisition(): the supplier must already be stored (else ValidationError). Make the id from the count (REQ-001, REQ-002...), create the Requisition, store it and return it.
        4. get_requisition(): return it, or raise ValidationError if the id is not found.
        5. list_requisitions(): return all of them.

    DONE WHEN:
        tests/test_m1.py: test_service_create_requisition, test_service_unknown_supplier all pass
    """

    def __init__(self):
        # TODO: create the empty dictionaries / lists listed above.
        pass

    def add_supplier(self, supplier):
        # TODO: store a supplier
        pass

    def create_requisition(self, supplier, prepared_by):
        # TODO: make a new Draft requisition with an id like REQ-001
        pass

    def get_requisition(self, requisition_id):
        # TODO: find one
        pass

    def list_requisitions(self):
        # TODO: return all
        pass
