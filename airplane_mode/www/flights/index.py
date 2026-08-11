import frappe


def get_context(context):
    flights = frappe.get_all(
        "Airplane Flight",
        filters={"is_published": 1},
        fields=[
            "name", "route", "airplane",
            "source_airport_code", "destination_airport_code",
            "date_of_departure", "time_of_departure", "duration",
        ],
        order_by="date_of_departure asc",
    )

    for flight in flights:
        flight.airline = frappe.db.get_value("Airplane", flight.airplane, "airline")
        flight.formatted_date = frappe.utils.format_date(flight.date_of_departure, "d MMMM, YYYY")
        flight.formatted_duration = frappe.utils.format_duration(flight.duration)

    context.flights = flights