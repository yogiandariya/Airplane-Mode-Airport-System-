# Copyright (c) 2026, VIJAY and contributors

# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator
from frappe.utils import get_datetime, now_datetime


class AirplaneFlight(WebsiteGenerator):
    website = frappe._dict(
        template="templates/generators/airplane_flight.html",
        condition_field="is_published",
        page_title_field="route",
    )

    def before_save(self):
        self.set_route()

    def validate(self):
        self.validate_airports()
        self.validate_departure_datetime()

    def on_submit(self):
    	self.db_set("status", "Completed")

    def validate_airports(self):
        if self.source_airport == self.destination_airport:
            frappe.throw(
                "Source Airport and Destination Airport cannot be the same."
            )

    def validate_departure_datetime(self):
        departure = get_datetime(
            f"{self.date_of_departure} {self.time_of_departure}"
        )

        if departure < now_datetime():
            frappe.throw(
                "Departure Date/Time cannot be in the past."
            )
    
    def get_context(self, context):
        context.airline = frappe.db.get_value("Airplane", self.airplane, "airline")
        context.formatted_date = frappe.utils.format_date(self.date_of_departure, "d MMMM, YYYY")
        context.formatted_duration = frappe.utils.format_duration(self.duration)