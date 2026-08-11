frappe.ready(function() {
    // bind events here
    // Runs once the web form has loaded
    set_flight_price();

    // Also re-run if the Flight field changes (e.g. user is on the page and switches selection)
    frappe.web_form.on("flight", () => {
        set_flight_price();
    });

    function set_flight_price() {
        let flight = frappe.web_form.get_value("flight");
        if (flight) {
            // For now, setting a fixed placeholder price — replace with real pricing logic later if needed
            frappe.web_form.set_value("flight_price", 10000);
        }
    }
});