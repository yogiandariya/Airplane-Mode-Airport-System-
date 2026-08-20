// Copyright (c) 2026, VIJAY and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airport Shop", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Airport Shop", {
    refresh(frm) {
        frm.set_query("shop_type", () => {
            return {
                filters: {
                    enabled: 1,
                },
            };
        });
    },
});