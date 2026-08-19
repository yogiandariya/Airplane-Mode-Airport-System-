// Copyright (c) 2026, VIJAY and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airplane Ticket", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Airplane Ticket", {
    refresh(frm) {
        frm.add_custom_button("Assign Seat", () => {
            show_seat_dialog(frm);
        });
    },
});

function show_seat_dialog(frm) {
    let dialog = new frappe.ui.Dialog({
        title: "Assign Seat",
        fields: [
            {
                label: "Seat Number",
                fieldname: "seat_number",
                fieldtype: "Data",
                reqd: 1,
                default: frm.doc.seat || "",
            },
        ],
        primary_action_label: "Assign",
        primary_action(values) {
            frm.set_value("seat", values.seat_number);
            dialog.hide();
            frappe.show_alert({
                message: `Seat set to ${values.seat_number}`,
                indicator: "green",
            });
        },
    });

    dialog.show();
}