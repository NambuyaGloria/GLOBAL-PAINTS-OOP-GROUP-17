
from datetime import date, datetime

from exceptions import ValidationError, IllegalStateError


# =====================================================================
# 1. VEHICLE
# =====================================================================

class Vehicle:

    def __init__(self, vehicle_id, registration_number, vehicle_type,
                 carrying_capacity_kg, insurance_expiry_date):

        if not registration_number or not registration_number.strip():
            raise ValidationError("Registration number cannot be empty")

        if vehicle_type not in ["Truck", "Jaj", "Car"]:
            raise ValidationError("Vehicle type must be Truck, Jaj or Car")

        if carrying_capacity_kg <= 0:
            raise ValidationError("Carrying capacity must be greater than zero")

        if not isinstance(insurance_expiry_date, date):
            raise ValidationError("Insurance expiry date must be a date")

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
    def vehicle_status(self):
        return self.__vehicle_status

    def is_insured(self, on_date):
        return self.__insurance_expiry_date >= on_date

    def is_available(self):
        return self.__vehicle_status == "Available"

    def set_status(self, status):

        allowed_statuses = [
            "Available",
            "On delivery",
            "Out of service"
        ]

        if status not in allowed_statuses:
            raise ValidationError("Invalid vehicle status")

        self.__vehicle_status = status


# =====================================================================
# 2. DRIVER
# =====================================================================

class Driver:

    def __init__(self, driver_id, first_name, last_name,
                 phone_number, permit_number, permit_class,
                 permit_expiry_date):

        if not first_name or not first_name.strip():
            raise ValidationError("First name cannot be empty")

        if not last_name or not last_name.strip():
            raise ValidationError("Last name cannot be empty")

        if not permit_number or not permit_number.strip():
            raise ValidationError("Permit number cannot be empty")

        if not isinstance(permit_expiry_date, date):
            raise ValidationError("Permit expiry date must be a date")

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
    def driver_status(self):
        return self.__driver_status

    def get_full_name(self):
        return f"{self.__first_name} {self.__last_name}"

    def has_valid_permit(self, on_date):
        return self.__permit_expiry_date >= on_date

    def is_available(self):
        return self.__driver_status == "Available"

    def set_status(self, status):

        allowed_statuses = [
            "Available",
            "On delivery",
            "Suspended"
        ]

        if status not in allowed_statuses:
            raise ValidationError("Invalid driver status")

        self.__driver_status = status


# =====================================================================
# 3. DELIVERY
# =====================================================================

class Delivery:

    def __init__(self, delivery_id, stock_out, vehicle,
                 driver, destination):

        if not stock_out.is_released():
            raise IllegalStateError(
                "StockOut must be released before delivery"
            )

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
    def vehicle(self):
        return self.__vehicle

    @property
    def driver(self):
        return self.__driver

    @property
    def delivery_status(self):
        return self.__delivery_status

    def start_delivery(self, departure_time):

        if self.__delivery_status != "Scheduled":
            raise IllegalStateError(
                "Only scheduled deliveries can start"
            )

        if not isinstance(departure_time, datetime):
            raise ValidationError("Departure time must be a datetime")

        self.__departure_time = departure_time
        self.__delivery_status = "In transit"

        return self.__delivery_status

    def complete_delivery(self, arrival_time, received_by):

        if self.__delivery_status != "In transit":
            raise IllegalStateError(
                "Delivery must be in transit before completion"
            )

        if not isinstance(arrival_time, datetime):
            raise ValidationError("Arrival time must be a datetime")

        if arrival_time <= self.__departure_time:
            raise ValidationError(
                "Arrival time must be after departure time"
            )

        if not received_by or not received_by.strip():
            raise ValidationError("Receiver name cannot be empty")

        self.__arrival_time = arrival_time
        self.__received_by = received_by
        self.__delivery_status = "Delivered"

        return self.__delivery_status

    def mark_failed(self):

        if self.__delivery_status != "In transit":
            raise IllegalStateError(
                "Only deliveries in transit can be marked as failed"
            )

        self.__delivery_status = "Failed"

        return self.__delivery_status


# =====================================================================
# 4. FLEET SERVICE
# =====================================================================

class FleetService:

    def __init__(self):

        self.vehicles = {}
        self.drivers = {}
        self.deliveries = {}

    def add_vehicle(self, vehicle):

        for existing_vehicle in self.vehicles.values():

            if (existing_vehicle.registration_number ==
                    vehicle.registration_number):

                raise ValidationError(
                    "Vehicle registration number already exists"
                )

        if vehicle.vehicle_id in self.vehicles:
            raise ValidationError("Vehicle ID already exists")

        self.vehicles[vehicle.vehicle_id] = vehicle

    def add_driver(self, driver):

        if driver.driver_id in self.drivers:
            raise ValidationError("Driver ID already exists")

        self.drivers[driver.driver_id] = driver

    def check_eligibility(self, vehicle, driver, on_date):

        if not vehicle.is_available():
            raise IllegalStateError("Vehicle is not available")

        if not vehicle.is_insured(on_date):
            raise IllegalStateError("Vehicle insurance has expired")

        if not driver.is_available():
            raise IllegalStateError("Driver is not available")

        if not driver.has_valid_permit(on_date):
            raise IllegalStateError("Driver permit has expired")

        return True

    def schedule_delivery(self, stock_out, vehicle, driver, destination):

        self.check_eligibility(vehicle, driver, date.today())

        delivery_id = f"DEL-{len(self.deliveries) + 1:03d}"

        delivery = Delivery(
            delivery_id,
            stock_out,
            vehicle,
            driver,
            destination
        )

        self.deliveries[delivery_id] = delivery

        return delivery

    def start_delivery(self, delivery, departure_time):

        self.check_eligibility(
            delivery.vehicle,
            delivery.driver,
            departure_time.date()
        )

        result = delivery.start_delivery(departure_time)

        delivery.vehicle.set_status("On delivery")
        delivery.driver.set_status("On delivery")

        return result

    def complete_delivery(self, delivery, arrival_time, received_by):

        result = delivery.complete_delivery(
            arrival_time,
            received_by
        )

        delivery.vehicle.set_status("Available")
        delivery.driver.set_status("Available")

        return result
