# Copyright (c) 2026, VIJAY and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirportShop(WebsiteGenerator):

    website = frappe._dict(
        template="templates/generators/airport_shop.html",
        condition_field="is_published",
        page_title_field="shop_name",
    )

    def before_save(self):
        self.set_route()

    def set_route(self):
        expected_route = f"shops/{self.name}"
        if self.route != expected_route:
            self.route = expected_route

    def get_context(self, context):
        context.tenant_name = None

        active_contract = frappe.get_all(
            "Shop Lease Contract",
            filters={
                "shop": self.name,
                "docstatus": 1,
                "status": "Active",
            },
            fields=["tenant"],
            limit=1,
        )

        if active_contract:
            context.tenant_name = frappe.db.get_value(
                "Tenant",
                active_contract[0].tenant,
                "tenant_name",
            )
