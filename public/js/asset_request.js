// frappe.ui.form.on('Asset Request', {
//     onload: function(frm) {
//         // Display welcome message
//         frappe.msgprint('Welcome to the Asset Request form!');
//     }
// });

// frappe.ui.form.on('Asset Request Item', {
//     item_group: function(frm, cdt, cdn) {
//         // Check for duplicate item groups
//         var itemGroupsCount = countDuplicateItemGroups(frm);
//         if (itemGroupsCount > 1) {
//             frappe.msgprint({
//                 title: __('Duplicate Item Groups'),
//                 indicator: 'red',
//                 message: __('Item Group <strong>{0}</strong> appears more than once in the Product table.', [itemGroupsCount]),
//             });
//         }
//     },

//     required_by_date: function(frm, cdt, cdn) {
//         // Validate required by date
//         validateRequiredByDate(frm);
//     }
// });

// function countDuplicateItemGroups(frm) {
//     var itemGroups = {};
//     var duplicateCount = 0;

//     frm.doc.items.forEach(function(row, index) {
//         if (row.item_group) {
//             if (itemGroups[row.item_group]) {
//                 duplicateCount++;
//                 frappe.msgprint({
//                     title: __('Duplicate Item Groups'),
//                     indicator: 'red',
//                     message: __('Item Group <strong>{0}</strong> appears more than once in the Product table at row {1}.', [row.item_group, index + 1]),
//                 });
//             } else {
//                 itemGroups[row.item_group] = true;
//             }
//         }
//     });

//     return duplicateCount;
// }

// function validateRequiredByDate(frm) {
//     var today = frappe.datetime.nowdate();

//     frm.doc.items.forEach(function(row, index) {
//         if (row.required_by_date && frappe.datetime.get_diff(today, row.required_by_date) > 0) {
//             frappe.msgprint({
//                 title: __('Invalid Required By Date'),
//                 indicator: 'red',
//                 message: __('Required by date should be today or later for Item <strong>{0}</strong> at row {1}.', [row.item_group, index + 1]),
//             });
//         }
//     });
// }


// // The above code efficiently displays errors but don't clears fields for duplicate items or backdated entries in Asset Request form rows.




















// // // // Below code shows instant errors for backdated entries or duplicate items in Asset Request form rows

frappe.ui.form.on('Asset Request', {
    // onload: function (frm) {
    //     if (!frm.doc.employee_name) {
    //         frappe.msgprint(__('Welcome to Asset Request Form!'));
    //     }
    // },

    validate: function(frm) {
        // Check for duplicate item groups and backdated required by date
        var duplicateCount = countDuplicateItemGroups(frm);
        var backdatedCount = validateRequiredByDate(frm);

        if (duplicateCount > 0 || backdatedCount > 0) {
            frappe.validated = false;
        }
    }
});

frappe.ui.form.on('Asset Request Item', {
    item_group: function(frm, cdt, cdn) {
        // Check for duplicate item groups
        countDuplicateItemGroups(frm);
    },

    required_by_date: function(frm, cdt, cdn) {
        // Validate required by date
        validateRequiredByDate(frm);
    }
});

function countDuplicateItemGroups(frm) {
    var itemGroups = {};
    var duplicateCount = 0;

    frm.doc.items.forEach(function(row, index) {
        if (row.item_group) {
            if (itemGroups[row.item_group]) {
                duplicateCount++;
                frappe.msgprint({
                    title: __('Duplicate Item Groups'),
                    indicator: 'red',
                    message: __('Item Group <strong>{0}</strong> appears more than once in the Product table at row {1}.', [row.item_group, index + 1]),
                });

                // Clear the field if duplicate value
                frappe.model.set_value(row.doctype, row.name, 'item_group', '');
            } else {
                itemGroups[row.item_group] = true;
            }
        }
    });

    return duplicateCount;
}

function validateRequiredByDate(frm) {
    var today = frappe.datetime.nowdate();
    var backdatedCount = 0;

    frm.doc.items.forEach(function(row, index) {
        if (row.required_by_date && row.required_by_date < today) {
            backdatedCount++;
            frappe.msgprint({
                title: __('Invalid Required By Date'),
                indicator: 'red',
                message: __('Required by date should be today or later for Item <strong>{0}</strong> at row {1}.', [row.item_group, index + 1]),
            });

            // Clear the field if back date is selected
            frappe.model.set_value(row.doctype, row.name, 'required_by_date', '');
        }
    });

    return backdatedCount;
}

















// contact_no_field_validate_on_incorrect_enteries


frappe.ui.form.on('Asset Request', {
    validate: function(frm) {
        var contactNumber = frm.doc.contact_no;

        // Check if the contact number is less than 13 characters or if any letter is found
        if (!contactNumber || contactNumber.length < 13 || !/^\+\d+$/.test(contactNumber)) {
            frappe.msgprint({
                title: __('Invalid or Missing Contact Number'),
                indicator: 'red',
                message: __('Please enter a valid contact number with country code +91.'),
            });
            frappe.validated = false;
        }
    }
});

