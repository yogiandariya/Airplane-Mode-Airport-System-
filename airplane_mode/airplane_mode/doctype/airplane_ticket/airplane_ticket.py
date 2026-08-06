# Copyright (c) 2026, VIJAY and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class AirplaneTicket(Document):
	pass
    # def validate(self):
    #     self.validate_airports()
    #     self.validate_departure_datetime()
    #     self.validate_capacity()

    # def validate_airports(self):
    #     if self.source_airport == self.destination_airport:
    #         frappe.throw("Source Airport and Destination Airport cannot be the same.")

    # def validate_departure_datetime(self):
    #     departure = get_datetime(f"{self.departure_date} {self.departure_time}")
    #     if departure < now_datetime():
    #         frappe.throw("Departure Date/Time cannot be in the past.")

    # def validate_capacity(self):
    #     capacity = frappe.db.get_value("Airplane", self.flight, "capacity")
    #     booked_count = frappe.db.count(
    #         "Airplane Ticket",
    #         {
    #             "flight": self.flight,
    #             "departure_date": self.departure_date,
    #             "docstatus": 1,
    #             "name": ["!=", self.name or ""],
    #         },
    #     )
    #     if capacity and booked_count >= capacity:
    #         frappe.throw(f"This flight is fully booked (capacity: {capacity}).")

    # def on_cancel(self):
    #     # No capacity to release explicitly since we count docstatus=1 dynamically,
    #     # but this hook is where you'd add cancellation-specific logic
    #     # e.g. notify passenger, log audit trail, etc.
