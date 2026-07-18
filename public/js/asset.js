frappe.ui.form.on('Asset', {
    validate: function(frm) {
        // Get the value of the warranty_expires field
        var warrantyExpires = frm.doc.warranty_expires;

        // Perform real-time validation
        if (!warrantyExpires) {
            frappe.msgprint({
                title: __('Warranty Expires Validation'),
                indicator: 'red',
                message: __('Warranty Expires cannot be empty. Please enter a valid date.'),
            });
            frappe.validated = false; // Prevent saving the form
            frm.set_value('warranty_expires', ''); // Clear the field
        } else {
            // Check if the warranty expiration date is in the past
            var today = frappe.datetime.get_today();
            if (warrantyExpires < today) {
                frappe.msgprint({
                    title: __('Warranty Expires Validation'),
                    indicator: 'red',
                    message: __('Warranty Expires date must be in the future.'),
                });
                frappe.validated = false; // Prevent saving the form
                frm.set_value('warranty_expires', ''); // Clear the field
            }
        }
    },

    // Real-time validation on change of warranty_expires field
    warranty_expires: function(frm) {
        var warrantyExpires = frm.doc.warranty_expires;

        if (warrantyExpires) {
            // Check if the warranty expiration date is in the past
            var today = frappe.datetime.get_today();
            if (warrantyExpires < today) {
                frappe.msgprint({
                    title: __('Warranty Expires Validation'),
                    indicator: 'red',
                    message: __('Warranty Expires date must be in the future.'),
                });
                frm.set_value('warranty_expires', ''); // Clear the field
            }
        }
    }
});
