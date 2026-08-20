# Copyright (c) 2026, VIJAY and contributors
# For license information, please see license.txt

import frappe
import random
import string
from frappe.website.website_generator import WebsiteGenerator
from frappe.utils import get_datetime, now_datetime, getdate, today


class AirplaneTicket(WebsiteGenerator):
    def before_insert(self):
        self.set_seat()

    def validate(self):
        self.validate_airports()
        self.validate_departure_datetime()
        self.validate_capacity()
        self.remove_duplicate_addons()
        self.calculate_total_amount()

    # def before_submit(self):
    #     self.validate_boarding_status()
    def set_seat(self):
        seat_number = random.randint(1, 99)
        seat_letter = random.choice(string.ascii_uppercase[:5])  # A, B, C, D, E
        self.seat = f"{seat_number}{seat_letter}"


    # ---- existing validations ----
    def validate_airports(self):
        if self.source_airport == self.destination_airport:
            frappe.throw("Source Airport and Destination Airport cannot be the same.")

    def validate_departure_datetime(self):
        departure = get_datetime(f"{self.departure_date} {self.departure_time}")
        if departure < now_datetime():
            frappe.throw("Departure Date/Time cannot be in the past.")

    def validate_capacity(self):
        airplane = frappe.db.get_value("Airplane Flight", self.flight, "airplane")
        capacity = frappe.db.get_value("Airplane", airplane, "capacity")

        existing_tickets = frappe.db.count(
            "Airplane Ticket",
            {
                "flight": self.flight,
                "name": ["!=", self.name or ""],
            },
        )

        if capacity and existing_tickets >= capacity:
            frappe.throw(
                f"Cannot book this ticket. Flight {self.flight} is already at full capacity ({capacity} seats)."
            )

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

    # ---- new: remove duplicate add-ons ----
    def remove_duplicate_addons(self):
        seen = set()
        unique_rows = []
        for row in self.add_ons:
            if row.item not in seen:
                seen.add(row.item)
                unique_rows.append(row)
        self.add_ons = unique_rows

    # ---- new: calculate total amount ----
    def calculate_total_amount(self):
        addon_total = sum(row.amount or 0 for row in self.add_ons)
        self.total_amount = (self.flight_price or 0) + addon_total

    # ---- new: block submission unless Boarded ----
    # def validate_boarding_status(self):
    #     if self.status != "Boarded":
    #         frappe.throw("Ticket can only be submitted once the status is 'Boarded'.")
   