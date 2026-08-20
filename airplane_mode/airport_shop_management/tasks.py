import frappe
from frappe.utils import get_first_day, today


def send_rent_reminders():
    reminders_enabled = frappe.db.get_single_value(
        "Airport Shop Settings",
        "enable_rent_reminders",
    )

    if not reminders_enabled:
        return

    month_start = get_first_day(today())

    contracts = frappe.get_all(
        "Shop Lease Contract",
        filters={
            "docstatus": 1,
            "status": "Active",
        },
        fields=[
            "name",
            "tenant",
            "rent_amount",
            "shop",
        ],
    )

    for contract in contracts:
        already_paid = frappe.db.exists(
            "Shop Rent Payment",
            {
                "contract": contract.name,
                "for_month": month_start,
            },
        )

        if already_paid:
            continue

        tenant_email = frappe.db.get_value(
            "Tenant",
            contract.tenant,
            "email",
        )

        if not tenant_email:
            continue

        frappe.sendmail(
            recipients=[tenant_email],
            subject="Rent Due Reminder",
            message=(
                f"Rent of {contract.rent_amount} is due "
                f"for shop {contract.shop} this month."
            ),
        )