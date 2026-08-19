# Copyright (c) 2026, VIJAY and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Airport(Document):
	pass
	# def validate(self):
    #     self.validate_code()

    # def validate_code(self):
    #     if self.code:
    #         self.code = self.code.strip().upper()
    #         if len(self.code) != 3 or not self.code.isalpha():
    #             frappe.throw("Airport Code must be a 3-letter code (e.g. BLR, BOM).")
