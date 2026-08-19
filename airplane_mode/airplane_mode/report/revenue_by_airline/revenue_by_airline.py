# # Copyright (c) 2026, VIJAY and contributors
# # For license information, please see license.txt

# # import frappe
# from frappe import _


# def execute(filters: dict | None = None):
#     """Return columns and data for the report.

#     This is the main entry point for the report. It accepts the filters as a
#     dictionary and should return columns and data. It is called by the framework
#     every time the report is refreshed or a filter is updated.
#     """
#     columns = get_columns()
#     data = get_data()

#     return columns, data

# def execute_snapshot_report(filters: dict | None = None):
#     """Return columns and data for the report.

#     This is the main entry point for snapshot report. When 'Synced
#     Report' is enabled in report, framework will call this method
#     every time the report is refreshed or a filter is updated. It
#     accepts the same filters as normal execute. But a utility method -
#     get_latest_sync, is also imported.

#     """
#     from frappe.database.duckdb.database import get_latest_sync

#     columns = get_columns()
#     data = get_data()

#     return columns, data

# def get_columns() -> list[dict]:
#     """Return columns for the report.

#     One field definition per column, just like a DocType field definition.
#     """
#     return [
#         {
#             "label": _("Column 1"),
#             "fieldname": "column_1",
#             "fieldtype": "Data",
#         },
#         {
#             "label": _("Column 2"),
#             "fieldname": "column_2",
#             "fieldtype": "Int",
#         },
#     ]


# def get_data() -> list[list]:
#     """Return data for the report.

#     The report data is a list of rows, with each row being a list of cell values.
#     """
#     return [
#         ["Row 1", 1],
#         ["Row 2", 2],
#     ]
import frappe
from frappe.query_builder import DocType
from frappe.query_builder.functions import Sum, IfNull


def execute(filters=None):
    columns = get_columns()
    data = get_data()
    chart = get_chart(data)
    report_summary = get_report_summary(data)
    return columns, data, None, chart, report_summary


def get_columns():
    return [
        {
            "label": "Airline",
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 200,
        },
        {
            "label": "Revenue",
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 150,
        },
    ]


def get_data():
    Airline = DocType("Airline")
    Airplane = DocType("Airplane")
    Flight = DocType("Airplane Flight")
    Ticket = DocType("Airplane Ticket")

    query = (
        frappe.qb.from_(Airline)
        .left_join(Airplane)
        .on(Airplane.airline == Airline.name)
        .left_join(Flight)
        .on(Flight.airplane == Airplane.name)
        .left_join(Ticket)
        .on((Ticket.flight == Flight.name) & (Ticket.docstatus == 1))
        .select(
            Airline.name.as_("airline"),
            IfNull(Sum(Ticket.total_amount), 0).as_("revenue"),
        )
        .groupby(Airline.name)
        .orderby(Airline.name)
    )

    return query.run(as_dict=True)


def get_chart(data):
    return {
        "data": {
            "labels": [row.airline for row in data],
            "datasets": [{"name": "Revenue", "values": [row.revenue for row in data]}],
        },
        "type": "donut",
    }


def get_report_summary(data):
    total_revenue = sum(row.revenue for row in data)
    return [
        {
            "label": "Total Revenue",
            "value": total_revenue,
            "datatype": "Currency",
            "indicator": "Green",
        }
    ]