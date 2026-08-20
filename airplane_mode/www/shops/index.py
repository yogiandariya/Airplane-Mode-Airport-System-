import frappe


def get_context(context):
    context.shops = frappe.get_all(
        "Airport Shop",
        filters={"is_published": 1},
        fields=["name", "route", "shop_number", "shop_name", "airport", "status", "area"],
        order_by="shop_number asc",
    )