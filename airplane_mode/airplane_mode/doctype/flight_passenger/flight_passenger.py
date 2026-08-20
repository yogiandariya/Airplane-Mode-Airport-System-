# Copyright (c) 2026, VIJAY and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class FlightPassenger(Document):
	pass
	# def before_save(self):
	# 	self.full_name = f"{self.first_name} {self.last_name}"
	# def validate(self):
    #     if getdate(self.date_of_birth) > getdate(today()):
    #         frappe.throw("Date of Birth cannot be in the future.")