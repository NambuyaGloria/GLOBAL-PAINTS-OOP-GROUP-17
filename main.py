import sys
from datetime import date, datetime, timedelta

from errors import ValidationError, IllegalStateError, InsufficientStockError, PermissionDeniedError
from m1_procurement import Supplier, ProcurementService
from m2_warehouse import InventoryService
from m3_storage import Product, User
from m5_distribution import Customer, DistributionService
from m6_fleet import Vehicle, Driver, FleetService
from roles import create_roles

ERRORS = (ValidationError, IllegalStateError, InsufficientStockError, PermissionDeniedError)


class App:
    """Holds the four services and the lists we need to make ids."""

    def __init__(self):
        self.procurement = ProcurementService()
        self.inventory = InventoryService()
        self.distribution = DistributionService(self.inventory)
        self.fleet = FleetService()
        self.product_count = 0
        self.customer_count = 0
        self.vehicle_count = 0
        self.driver_count = 0
        self.roles = create_roles()       # role name -> Role (each Role knows its permissions)
        self.user = None                  # the person logged in right now
        self.user_count = 0

    def perform(self, permission, action):
        """Run an action only if the logged-in user's role allows it."""
        if self.user is None or not self.user.can(permission):
            raise PermissionDeniedError("Your role is not allowed to do that")
        action(self)


# ---------------------------------------------------------------- small input helpers
def ask(text):
    return input(f"{text}: ").strip()


def ask_int(text):
    value = ask(text)
    try:
        return int(value)
    except ValueError:
        raise ValidationError(f"'{value}' is not a whole number")


def pick(text, things, label):
    """Show a numbered list and return the chosen thing."""
    if not things:
        raise IllegalStateError(f"There are no {text} yet")
    print(f"\n{text}:")
    for number, thing in enumerate(things, 1):
        print(f"  {number}. {label(thing)}")
    choice = ask_int("Choose a number")
    if choice < 1 or choice > len(things):
        raise ValidationError("That number is not in the list")
    return things[choice - 1]


def ask_date(text):
    value = ask(f"{text} (YYYY-MM-DD)")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValidationError("Use the date format YYYY-MM-DD")


def money(amount):
    return f"UGX {amount:,}"


# ---------------------------------------------------------------- procurement
def add_supplier(app):
    supplier_id = f"S{len(app.procurement.list_suppliers()) + 1}"
    supplier = Supplier(supplier_id, ask("Supplier name"), ask("Country"), ask("Contact number"))
    app.procurement.add_supplier(supplier)
    print("Added:", supplier.get_details())


def new_requisition(app):
    supplier = pick("Suppliers", app.procurement.list_suppliers(), lambda s: s.get_details())
    req = app.procurement.create_requisition(supplier, app.user.username)
    print("Created", req.requisition_id, "status", req.status)


def pick_requisition(app, status=None):
    reqs = app.procurement.list_requisitions()
    if status:
        reqs = [r for r in reqs if r.status == status]
    return pick("Requisitions", reqs,
                lambda r: f"{r.requisition_id} {r.supplier.supplier_name} [{r.status}] {money(r.get_total_cost())}")


def add_requisition_item(app):
    req = pick_requisition(app, "Draft")
    product = pick("Products", app.inventory.list_products(), lambda p: f"{p.product_code} {p.product_name}")
    req.add_item(product, ask_int("Quantity"), ask_int("Unit price (UGX)"))
    print("Item added. Total now", money(req.get_total_cost()))


def submit_requisition(app):
    req = pick_requisition(app, "Draft")
    req.submit()
    print(req.requisition_id, "is now", req.status)


def approve_requisition(app):
    req = pick_requisition(app, "Submitted")
    req.approve()
    print(req.requisition_id, "is now", req.status)


def list_requisitions(app):
    for req in app.procurement.list_requisitions():
        print(f"{req.requisition_id} | {req.supplier.supplier_name} | {req.status} | {money(req.get_total_cost())}")
        for item in req.items:
            print(f"     {item.quantity_requested} x {item.product.product_name} @ {money(item.unit_price)}")
    if not app.procurement.list_requisitions():
        print("No requisitions yet.")


# ---------------------------------------------------------------- warehouse
def register_product(app):
    app.product_count += 1
    product = Product(app.product_count, ask("Product code"), ask("Product name"), ask("Category"), ask_int("Unit price (UGX)"))
    app.inventory.register_product(product)
    print("Registered", product.product_name)


def receive_goods(app):
    req = pick_requisition(app, "Approved")
    item = pick("Items on the order", req.items, lambda i: f"{i.quantity_requested} x {i.product.product_name}")
    arrival = app.inventory.record_arrival(req, item.product, ask_int("Quantity expected"),
                                           ask_int("Quantity received"), app.user.username, ask("Driver / person who brought them"))
    print(f"Recorded {arrival.arrival_id}: shortage is {arrival.get_shortage()}. Now inspect it.")


def inspect_arrival(app):
    pending = [a for a in app.inventory.list_arrivals() if a.inspection_status == "Pending"]
    arrival = pick("Arrivals waiting for inspection", pending,
                   lambda a: f"{a.arrival_id} {a.get_product().product_name}, received {a.quantity_received}")
    damaged = ask_int("How many are damaged (0 if none)")
    description = ask("Damage description (blank if none)") if damaged > 0 else ""
    app.inventory.inspect_and_post(arrival, damaged, description, app.user.username)
    print_arrival(arrival)


def print_arrival(a):
    print(f"{a.arrival_id}: {a.get_product().product_name} | status {a.inspection_status}")
    print(f"   expected {a.quantity_expected}, received {a.quantity_received}")
    print(f"   good {a.get_accepted_quantity()}, damaged {a.get_damaged_quantity()}, missing {a.get_shortage()}")
    print(f"   balanced: {a.is_balanced()}")


def list_arrivals(app):
    arrivals = app.inventory.list_arrivals()
    for a in arrivals:
        print_arrival(a)
    if not arrivals:
        print("No arrivals yet.")


def stock_report(app):
    report = app.inventory.stock_report()
    if not report:
        print("No products yet.")
    for product in app.inventory.list_products():
        print(f"{product.product_code:10} {product.product_name:25} {report[product.product_code]:>8} in stock")


# ---------------------------------------------------------------- sales and transfers
def add_customer(app):
    app.customer_count += 1
    customer = Customer(f"C{app.customer_count}", ask("Customer name"), ask("Phone"), ask("Address"))
    app.distribution.add_customer(customer)
    print("Added:", customer.get_details())


def ask_lines(app, with_price):
    lines = []
    while True:
        product = pick("Products", app.inventory.list_products(),
                       lambda p: f"{p.product_code} {p.product_name} (in stock: {app.inventory.get_available(p)})")
        quantity = ask_int("Quantity")
        lines.append((product, quantity, ask_int("Price per tin (UGX)")) if with_price else (product, quantity))
        if ask("Add another line? (y/n)").lower() != "y":
            return lines


def new_sale(app):
    customer = pick("Customers", app.distribution.list_customers(), lambda c: c.get_details())
    sale = app.distribution.create_sale(customer, app.user.username, ask_lines(app, True))
    print("Created", sale.describe(), "- now process it.")


def new_transfer(app):
    destination = ask("Destination branch (e.g. Kireka)")
    transfer = app.distribution.create_transfer(destination, app.user.username, ask_lines(app, False))
    print("Created", transfer.describe(), "- now process it.")


def process_stock_out(app):
    waiting = [s for s in app.distribution.list_stock_outs() if not s.is_released()]
    stock_out = pick("Waiting to be processed", waiting, lambda s: s.describe())
    app.distribution.process(stock_out)
    print("Processed:", stock_out.describe())


def confirm_transfer(app):
    transfers = [s for s in app.distribution.list_stock_outs()
                 if hasattr(s, "confirm_receipt") and s.transfer_status == "Dispatched"]
    transfer = pick("Dispatched transfers", transfers, lambda s: s.describe())
    transfer.confirm_receipt(ask("Name of the person who received it at the branch"), date.today())
    print("Confirmed:", transfer.describe())


def list_stock_outs(app):
    for stock_out in app.distribution.list_stock_outs():
        print(stock_out.describe())
        for item in stock_out.get_items():
            print(f"     {item.quantity} x {item.product.product_name}")
    if not app.distribution.list_stock_outs():
        print("Nothing yet.")
    print("Total revenue so far:", money(app.distribution.total_revenue()))


# ---------------------------------------------------------------- reports
def count_by(things, attribute):
    counts = {}
    for thing in things:
        key = getattr(thing, attribute)
        counts[key] = counts.get(key, 0) + 1
    return counts


def business_summary(app):
    print("\n--- BUSINESS SUMMARY ---")
    print("Requisitions:", count_by(app.procurement.list_requisitions(), "status") or "none")
    print("Arrivals:    ", count_by(app.inventory.list_arrivals(), "inspection_status") or "none")
    print("Deliveries:  ", count_by(app.fleet.list_deliveries(), "delivery_status") or "none")
    print("Sales and transfers created:", len(app.distribution.list_stock_outs()))
    print("Revenue from processed sales:", money(app.distribution.total_revenue()))
    print("Stock now:")
    stock_report(app)


# ---------------------------------------------------------------- fleet
def add_vehicle(app):
    app.vehicle_count += 1
    vehicle = Vehicle(f"V{app.vehicle_count}", ask("Registration number"), ask("Type (Truck/Jaj/Car)"),
                      ask_int("Capacity (kg)"), ask_date("Insurance expiry"))
    app.fleet.add_vehicle(vehicle)
    print("Added vehicle", vehicle.registration_number)


def add_driver(app):
    app.driver_count += 1
    driver = Driver(f"D{app.driver_count}", ask("First name"), ask("Last name"), ask("Phone"),
                    ask("Permit number"), ask("Permit class"), ask_date("Permit expiry"))
    app.fleet.add_driver(driver)
    print("Added driver", driver.get_full_name())


def schedule_delivery(app):
    released = [s for s in app.distribution.list_stock_outs() if s.is_released()]
    stock_out = pick("Processed sales/transfers", released, lambda s: s.describe())
    vehicle = pick("Vehicles", app.fleet.list_vehicles(),
                   lambda v: f"{v.registration_number} {v.vehicle_type} [{v.vehicle_status}]")
    driver = pick("Drivers", app.fleet.list_drivers(), lambda d: f"{d.get_full_name()} [{d.driver_status}]")
    delivery = app.fleet.schedule_delivery(stock_out, vehicle, driver, ask("Destination"))
    print("Scheduled", delivery.delivery_id)


def pick_delivery(app, status):
    deliveries = [d for d in app.fleet.list_deliveries() if d.delivery_status == status]
    return pick(f"{status} deliveries", deliveries,
                lambda d: f"{d.delivery_id} {d.stock_out.stock_out_id} to {d.destination}")


def start_delivery(app):
    delivery = pick_delivery(app, "Scheduled")
    app.fleet.start_delivery(delivery, datetime.now())
    print(delivery.delivery_id, "is now", delivery.delivery_status)


def complete_delivery(app):
    delivery = pick_delivery(app, "In transit")
    minutes = ask_int("Minutes the trip took")
    app.fleet.complete_delivery(delivery, delivery.departure_time + timedelta(minutes=minutes), ask("Name of the person who received the goods"))
    print(delivery.delivery_id, "is now", delivery.delivery_status)


def list_deliveries(app):
    for d in app.fleet.list_deliveries():
        print(f"{d.delivery_id} | {d.stock_out.stock_out_id} -> {d.destination} | {d.delivery_status} | "
              f"{d.vehicle.registration_number} | {d.driver.get_full_name()}")
    if not app.fleet.list_deliveries():
        print("No deliveries yet.")


# ---------------------------------------------------------------- the demo story
def demo(app):
    print("=== 1. Set up: supplier, products, customer, vehicle, driver ===")
    supplier = Supplier("S1", "Akzo Nobel", "Kenya", "+254700000000")
    app.procurement.add_supplier(supplier)
    wall = Product(1, "PNT-001", "Wall Paint 20L", "Paint", 150000)
    thinner = Product(2, "THN-001", "Thinner 5L", "Solvent", 40000)
    app.inventory.register_product(wall)
    app.inventory.register_product(thinner)
    customer = Customer("C1", "Mukasa Hardware", "0772000000", "Kampala")
    app.distribution.add_customer(customer)
    vehicle = Vehicle("V1", "UBA 123X", "Truck", 5000, date.today() + timedelta(days=200))
    driver = Driver("D1", "Sam", "Okello", "0781000000", "PRM-77", "C", date.today() + timedelta(days=400))
    app.fleet.add_vehicle(vehicle)
    app.fleet.add_driver(driver)
    print("Done.\n")

    print("=== 2. Order paint (requisition) ===")
    req = app.procurement.create_requisition(supplier, "Paula")
    req.add_item(wall, 1000, 120000)
    req.add_item(thinner, 200, 30000)
    req.submit()
    req.approve()
    print(f"{req.requisition_id} {req.status}, total {money(req.get_total_cost())}\n")

    print("=== 3. Goods arrive: 1000 expected, 950 received ===")
    arrival = app.inventory.record_arrival(req, wall, 1000, 950, "Amina", "Driver Juma")
    print("Shortage:", arrival.get_shortage(), "\n")

    print("=== 4. Inspect: 100 damaged, then post the good ones into Storage ===")
    app.inventory.inspect_and_post(arrival, 100, "torn tins", "Amina")
    print_arrival(arrival)
    print("In stock:", app.inventory.get_available(wall), "\n")

    print("=== 5. One sale (200 tins) and one transfer to Kireka (300 tins), processed in ONE loop ===")
    sale = app.distribution.create_sale(customer, "Amina", [(wall, 200, 150000)])
    transfer = app.distribution.create_transfer("Kireka", "Amina", [(wall, 300)])
    app.distribution.process_all([sale, transfer])
    for stock_out in (sale, transfer):
        print(" ", stock_out.describe())
    print("Stock left:", app.inventory.get_available(wall))
    print("Total revenue:", money(app.distribution.total_revenue()), "(the transfer adds nothing)\n")

    print("=== 6. Kireka confirms the transfer ===")
    transfer.confirm_receipt("Branch manager", date.today())
    print(" ", transfer.describe())
    print("Stock at Namanve is still", app.inventory.get_available(wall), "\n")

    print("=== 7. Deliver the sale ===")
    delivery = app.fleet.schedule_delivery(sale, vehicle, driver, "Kampala")
    start = datetime.now()
    app.fleet.start_delivery(delivery, start)
    print(" ", delivery.delivery_id, delivery.delivery_status, "| vehicle", vehicle.vehicle_status)
    app.fleet.complete_delivery(delivery, start + timedelta(hours=2), "Mukasa")
    print(" ", delivery.delivery_id, delivery.delivery_status, "| vehicle", vehicle.vehicle_status, "\n")

    print("=== 8. Try to break the rules ===")
    attempts = [
        ("Sell more than we have", lambda: app.distribution.process(
            app.distribution.create_sale(customer, "Amina", [(wall, 99999, 150000)]))),
        ("Inspect the same arrival twice", lambda: app.inventory.inspect_and_post(arrival, 0, "", "Amina")),
        ("Receive goods for a Draft order", lambda: app.inventory.record_arrival(
            app.procurement.create_requisition(supplier, "Paula"), wall, 10, 10, "Amina", "Juma")),
    ]
    for label, action in attempts:
        try:
            action()
        except ERRORS as error:
            print(f"  {label}: REFUSED ({error})")
    print("Stock is still", app.inventory.get_available(wall))


# ---------------------------------------------------------------- the menu: every action and the permission it needs
#            (permission, group heading, what the user sees, the function)
ACTIONS = [
    ("add_supplier",         "PROCUREMENT",        "Add a supplier", add_supplier),
    ("new_requisition",      "PROCUREMENT",        "Create a new requisition (order)", new_requisition),
    ("add_requisition_item", "PROCUREMENT",        "Add an item to a Draft requisition", add_requisition_item),
    ("submit_requisition",   "PROCUREMENT",        "Submit a requisition for approval", submit_requisition),
    ("approve_requisition",  "PROCUREMENT",        "Approve a submitted requisition", approve_requisition),
    ("list_requisitions",    "PROCUREMENT",        "View requisitions", list_requisitions),
    ("register_product",     "WAREHOUSE",          "Register a new product", register_product),
    ("receive_goods",        "WAREHOUSE",          "Receive goods (record an arrival)", receive_goods),
    ("inspect_arrival",      "WAREHOUSE",          "Inspect an arrival and post it to stock", inspect_arrival),
    ("list_arrivals",        "WAREHOUSE",          "View arrivals", list_arrivals),
    ("add_customer",         "SALES AND TRANSFERS", "Add a customer", add_customer),
    ("new_sale",             "SALES AND TRANSFERS", "Create a sale", new_sale),
    ("new_transfer",         "SALES AND TRANSFERS", "Create a branch transfer", new_transfer),
    ("process_stock_out",    "SALES AND TRANSFERS", "Process a sale or transfer (stock leaves)", process_stock_out),
    ("confirm_transfer",     "SALES AND TRANSFERS", "Confirm a branch received a transfer", confirm_transfer),
    ("list_stock_outs",      "SALES AND TRANSFERS", "View sales and transfers (and revenue)", list_stock_outs),
    ("add_vehicle",          "FLEET AND DELIVERY", "Add a vehicle", add_vehicle),
    ("add_driver",           "FLEET AND DELIVERY", "Add a driver", add_driver),
    ("schedule_delivery",    "FLEET AND DELIVERY", "Schedule a delivery", schedule_delivery),
    ("start_delivery",       "FLEET AND DELIVERY", "Start a delivery", start_delivery),
    ("complete_delivery",    "FLEET AND DELIVERY", "Complete a delivery", complete_delivery),
    ("list_deliveries",      "FLEET AND DELIVERY", "View deliveries", list_deliveries),
    ("stock_report",         "REPORTS",            "Stock report", stock_report),
    ("business_summary",     "REPORTS",            "Business summary", business_summary),
]


def login(app):
    """Choose a role and give your name. Returns False if the user wants to exit."""
    roles = list(app.roles.values())
    while True:
        print("\n================ GLOBAL PAINTS UGANDA - NAMANVE ================")
        print("Who are you logging in as?")
        for number, role in enumerate(roles, 1):
            print(f"  {number}. {role.role_name}")
        print("  D. Load demo data first (fills the system with an example)")
        print("  0. Exit")
        choice = ask("Choose").lower()
        if choice == "0":
            return False
        if choice == "d":
            if app.inventory.list_products():
                print("Demo data can only be loaded into an empty system.")
            else:
                demo(app)
            continue
        if not choice.isdigit() or not 1 <= int(choice) <= len(roles):
            print("Please choose a number from the list.")
            continue
        role = roles[int(choice) - 1]
        try:
            name = ask("Your name")
            app.user_count += 1
            app.user = User(app.user_count, name, role)
        except ERRORS as error:
            print(f"!! {error}")
            continue
        print(f"\nWelcome, {app.user.get_details()}")
        return True


def work_as_user(app):
    """The menu for the logged-in user. Returns 'switch' or 'exit'."""
    while True:
        allowed = [a for a in ACTIONS if app.user.can(a[0])]     # only what this role may do
        print(f"\n----- {app.user.get_details()} -----")
        heading = None
        for number, (_, group, label, _) in enumerate(allowed, 1):
            if group != heading:
                heading = group
                print(f"[{group}]")
            print(f"  {number}. {label}")
        print("  S. Switch role / log out")
        print("  0. Exit")
        choice = ask("Choose").lower()
        if choice == "0":
            return "exit"
        if choice == "s":
            return "switch"
        if not choice.isdigit() or not 1 <= int(choice) <= len(allowed):
            print("Please choose a number from the menu.")
            continue
        permission, _, _, action = allowed[int(choice) - 1]
        try:
            app.perform(permission, action)
        except ERRORS as error:
            print(f"!! Not allowed: {error}")


def main():
    app = App()
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo(app)
        return
    try:
        while login(app):
            if work_as_user(app) == "exit":
                break
            app.user = None
    except (EOFError, KeyboardInterrupt):
        print()
    print("Goodbye.")


if __name__ == "__main__":
    main()
