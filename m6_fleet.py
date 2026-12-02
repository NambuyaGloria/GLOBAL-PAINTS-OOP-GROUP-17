from datetime import date

from errors import ValidationError, IllegalStateError


class Vehicle:
    TYPES = ("Truck", "Jaj", "Car")
    STATUSES = ("Available", "Reserved", "On delivery", "Out of service")

    def __init__(self, vehicle_id, registration_number, vehicle_type, carrying_capacity_kg, insurance_expiry_date):
        if str(registration_number).strip() == "":
            raise ValidationError("Registration number cannot be empty")
        if carrying_capacity_kg <= 0:
            raise ValidationError("Capacity must be more than 0")
        if vehicle_type not in Vehicle.TYPES:
            raise ValidationError("Vehicle type must be Truck, Jaj or Car")
        self.__vehicle_id = vehicle_id
        self.__registration_number = registration_number
        self.__vehicle_type = vehicle_type
        self.__carrying_capacity_kg = carrying_capacity_kg
        self.__insurance_expiry_date = insurance_expiry_date
        self.__vehicle_status = "Available"

    @property
    def vehicle_id(self):
        return self.__vehicle_id

    @property
    def registration_number(self):
        return self.__registration_number

    @property
    def vehicle_type(self):
        return self.__vehicle_type

    @property
    def carrying_capacity_kg(self):
        return self.__carrying_capacity_kg

    @property
    def insurance_expiry_date(self):
        return self.__insurance_expiry_date

    @property
    def vehicle_status(self):
        return self.__vehicle_status

    def is_insured(self, on_date):
        return on_date <= self.__insurance_expiry_date

    def is_available(self):
        return self.__vehicle_status == "Available"

    def set_status(self, status):
        if status not in Vehicle.STATUSES:
            raise ValidationError("Invalid vehicle status")
        self.__vehicle_status = status


class Driver:
    STATUSES = ("Available", "Reserved", "On delivery", "Suspended")

    def __init__(self, driver_id, first_name, last_name, phone_number, permit_number, permit_class, permit_expiry_date):
        for value in (first_name, last_name, permit_number):
            if str(value).strip() == "":
                raise ValidationError("Names and permit number cannot be empty")
        self.__driver_id = driver_id
        self.__first_name = first_name
        self.__last_name = last_name
        self.__phone_number = phone_number
        self.__permit_number = permit_number
        self.__permit_class = permit_class
        self.__permit_expiry_date = permit_expiry_date
        self.__driver_status = "Available"

    @property
    def driver_id(self):
        return self.__driver_id

    @property
    def phone_number(self):
        return self.__phone_number

    @property
    def permit_number(self):
        return self.__permit_number

    @property
    def permit_class(self):
        return self.__permit_class

    @property
    def permit_expiry_date(self):
        return self.__permit_expiry_date

    @property
    def driver_status(self):
        return self.__driver_status

    def get_full_name(self):
        return f"{self.__first_name} {self.__last_name}"

    def has_valid_permit(self, on_date):
        return on_date <= self.__permit_expiry_date

    def is_available(self):
        return self.__driver_status == "Available"

    def set_status(self, status):
        if status not in Driver.STATUSES:
            raise ValidationError("Invalid driver status")
        self.__driver_status = status


class Delivery:
    
    def __init__(self, delivery_id, stock_out, vehicle, driver, destination):
        if not stock_out.is_released():
            raise IllegalStateError("The stock out must be processed before it is delivered")
        if str(destination).strip() == "":
            raise ValidationError("Destination cannot be empty")
        self.__delivery_id = delivery_id
        self.__stock_out = stock_out
        self.__vehicle = vehicle
        self.__driver = driver
        self.__destination = destination
        self.__departure_time = None
        self.__arrival_time = None
        self.__received_by = None
        self.__delivery_status = "Scheduled"

    @property
    def delivery_id(self):
        return self.__delivery_id

    @property
    def stock_out(self):
        return self.__stock_out

    @property
    def vehicle(self):
        return self.__vehicle

    @property
    def driver(self):
        return self.__driver

    @property
    def destination(self):
        return self.__destination

    @property
    def departure_time(self):
        return self.__departure_time

    @property
    def arrival_time(self):
        return self.__arrival_time

    @property
    def received_by(self):
        return self.__received_by

    @property
    def delivery_status(self):
        return self.__delivery_status

    def start_delivery(self, departure_time):
        if self.__delivery_status != "Scheduled":
            raise IllegalStateError("Only a Scheduled delivery can start")
        self.__departure_time = departure_time
        self.__delivery_status = "In transit"

    def complete_delivery(self, arrival_time, received_by):
        if self.__delivery_status != "In transit":
            raise IllegalStateError("Only a delivery In transit can be completed")
        if arrival_time <= self.__departure_time:
            raise ValidationError("Arrival must be after departure")
        if str(received_by).strip() == "":
            raise ValidationError("Received by cannot be empty")
        self.__arrival_time = arrival_time
        self.__received_by = received_by
        self.__delivery_status = "Delivered"

    def cancel(self):
        if self.__delivery_status != "Scheduled":
            raise IllegalStateError("Only a Scheduled delivery can be cancelled")
        self.__delivery_status = "Cancelled"

    def mark_failed(self):
        if self.__delivery_status != "In transit":
            raise IllegalStateError("Only a delivery In transit can fail")
        self.__delivery_status = "Failed"


class FleetService:

    def __init__(self):
        self.__vehicles = {}
        self.__drivers = {}
        self.__deliveries = {}

    def add_vehicle(self, vehicle):
        if vehicle.vehicle_id in self.__vehicles:
            raise ValidationError(f"Vehicle ID {vehicle.vehicle_id} already exists")
        for v in self.__vehicles.values():
            if v.registration_number == vehicle.registration_number:
                raise ValidationError(f"Registration {vehicle.registration_number} already exists")
        self.__vehicles[vehicle.vehicle_id] = vehicle

    def add_driver(self, driver):
        if driver.driver_id in self.__drivers:
            raise ValidationError(f"Driver ID {driver.driver_id} already exists")
        for existing in self.__drivers.values():
            if existing.permit_number == driver.permit_number:
                raise ValidationError(f"Permit {driver.permit_number} is already assigned")
        self.__drivers[driver.driver_id] = driver

    def list_vehicles(self):
        return list(self.__vehicles.values())

    def list_drivers(self):
        return list(self.__drivers.values())

    def list_deliveries(self):
        return list(self.__deliveries.values())

    def check_eligibility(self, vehicle, driver, on_date):
        if not vehicle.is_available():
            raise IllegalStateError(f"Vehicle {vehicle.registration_number} is not available")
        if not vehicle.is_insured(on_date):
            raise IllegalStateError(f"Vehicle {vehicle.registration_number} insurance has expired")
        if not driver.is_available():
            raise IllegalStateError(f"Driver {driver.get_full_name()} is not available")
        if not driver.has_valid_permit(on_date):
            raise IllegalStateError(f"Driver {driver.get_full_name()} permit has expired")

    def check_documents(self, vehicle, driver, on_date):
        if not vehicle.is_insured(on_date):
            raise IllegalStateError(f"Vehicle {vehicle.registration_number} insurance has expired")
        if not driver.has_valid_permit(on_date):
            raise IllegalStateError(f"Driver {driver.get_full_name()} permit has expired")

    def __has_active_delivery(self, stock_out):
        for d in self.__deliveries.values():
            same = d.stock_out.stock_out_id == stock_out.stock_out_id
            if same and d.delivery_status in ("Scheduled", "In transit", "Delivered"):
                return True
        return False

    def schedule_delivery(self, stock_out, vehicle, driver, destination):
        self.check_eligibility(vehicle, driver, date.today())
        if self.__has_active_delivery(stock_out):
            raise IllegalStateError(f"{stock_out.stock_out_id} already has an active delivery")
        delivery_id = f"DEL-{len(self.__deliveries) + 1:03d}"
        delivery = Delivery(delivery_id, stock_out, vehicle, driver, destination)
        vehicle.set_status("Reserved")
        driver.set_status("Reserved")
        self.__deliveries[delivery_id] = delivery
        return delivery

    def cancel_delivery(self, delivery):
        delivery.cancel()
        delivery.vehicle.set_status("Available")
        delivery.driver.set_status("Available")

    def start_delivery(self, delivery, departure_time):
        if delivery.vehicle.vehicle_status != "Reserved":
            raise IllegalStateError("Vehicle is not reserved for this delivery")
        if delivery.driver.driver_status != "Reserved":
            raise IllegalStateError("Driver is not reserved for this delivery")
        self.check_documents(delivery.vehicle, delivery.driver, departure_time.date())
        delivery.start_delivery(departure_time)
        delivery.vehicle.set_status("On delivery")
        delivery.driver.set_status("On delivery")

    def complete_delivery(self, delivery, arrival_time, received_by):
        delivery.complete_delivery(arrival_time, received_by)
        delivery.vehicle.set_status("Available")
        delivery.driver.set_status("Available")

    def fail_delivery(self, delivery):
        delivery.mark_failed()
        delivery.vehicle.set_status("Available")
        delivery.driver.set_status("Available")
