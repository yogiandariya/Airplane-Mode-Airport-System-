# Copyright (c) 2026, VIJAY and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ShopLeaseContract(Document):

    # def on_update(self):
    #     frappe.db.set_value("Airport Shop", self.shop, "status", "Occupied")

    # def on_cancel(self):
    #     frappe.db.set_value("Airport Shop", self.shop, "status", "Available")

    def before_insert(self):
        if not self.rent_amount:
            self.rent_amount = frappe.db.get_single_value(
                "Airport Shop Settings",
                "default_rent_amount"
            )