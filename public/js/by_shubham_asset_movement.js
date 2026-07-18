
frappe.ui.form.on('Asset Movement', {

    setup: (frm) => {
        frm.set_query("to_employee", "assets", (doc) => {
                return {
                        filters: {
                                company: doc.company
                        }
                };
        })
        frm.set_query("from_employee", "assets", (doc) => {
                return {
                        filters: {
                                company: doc.company
                        }
                };
        })
        frm.set_query("reference_name", (doc) => {
                return {
                        filters: {
                                company: doc.company,
                                docstatus: 1
                        }
                };
        })
        frm.set_query("reference_doctype", () => {
                return {
                        filters: {
                                name: ["in", ["Purchase Receipt", "Purchase Invoice"]]
                        }
                };
        }),
        frm.set_query("asset", "assets", () => {
            const filters = {
                status: ["not in", ["Draft"]]
            };
        
            if (frm.doc.purpose === 'Issue') {
                filters.custodian = "";
            } else if (frm.doc.purpose === 'Receipt') {
                filters.custodian = ['!=', ''];
            } else if (frm.doc.purpose === 'Transfer') {
                if (frm.doc.transfer_to === 'Location to Location' || frm.doc.transfer_to === 'Location (Store) to Desk') {
                    filters.custodian = '';
                    filters.asset_status = 'In Stock';
                } else if (frm.doc.transfer_to === 'Desk to Location (Store)') {
                    filters.user_type = 'Not User';
                    filters.asset_status = 'Allocated';
                }
            }
        
            // Check if doc.purpose has a value
            if (frm.doc.purpose) {
                // Get the current user's location from the user's doctype
                const currentUser = frappe.session.user;
                frappe.db.get_list('User', {
                    filters: {
                        name: currentUser
                    },
                    fields: ['location'],
                    limit: 1
                }).then((results) => {
                    if (results && results.length > 0) {
                        const currentUserLocation = results[0].location;
        
                        // Filter assets by location
                        filters.location = currentUserLocation;
                    }
                });
            }
        
            return { filters };
        })
        frm.set_query("target_location", "assets", () => {
                const filters = {};
                if (frm.doc.purpose === 'Transfer') {
                        if(frm.doc.transfer_to === 'Location to Location'){
                                filters.parent_location=''; 
                        }
                        else if (frm.doc.transfer_to === 'Location (Store) to Desk') {
                                // Filter to show locations with a "parent_location" value
                                filters.parent_location = ['!=', ''];
                        } 
                }    
                return { filters };
            });
        // frm.set_query("source_location", "assets", () => {
        //         const filters = {};
        //         if (frm.doc.purpose === 'Transfer') {
        //             if (frm.doc.transfer_to === 'Location to Location' || frm.doc.transfer_to === 'Location (Store) to Desk') {
        //                 // Filter to show locations with no value in "parent_location" field
        //                 filters.parent_location = '';
        //             } else if (frm.doc.transfer_to === 'Desk to Location (Store)') {
        //                 // Filter to show locations with a "parent_location" value
        //                 filters.parent_location = ['!=', ''];
        //             } 
        //         }
            
        //         return { filters };
        //     });

    //         // Assets filtering by Current user/employee location
    //     frm.set_query("asset", "assets", () => {
    //             const filters = {
    //                 status: ["not in", ["Draft"]],
    //                 custodian: ""
    //             };
            
    //             // Get the current logged-in user's location from the Employee doctype
    //             const currentUser = frappe.session.user;
    //             frappe.db.get_list('Employee', { filters: { user_id: currentUser }, fields: ['location'], limit: 1 }).then((results) => {
    //                 if (results && results.length > 0) {
    //                     const currentUserLocation = results[0].location;
                        
    //                     // Filter assets where the "location" field matches the current user's location
    //                     filters.location = currentUserLocation;
    //                 }
    //             });
            
    //             return { filters };
    //         })
    },

    asset_request: function(frm, cdt, cdn) {
        var asset_request = frm.doc.asset_request;
        
        if (asset_request != '') {
            frappe.call({
                method: 'frappe.client.get_value',
                args: {
                    doctype: 'Asset Request',
                    filters: { 'name': asset_request },
                    fieldname: ['employee']
                },
                callback: function(response) {
                    var employee = response.message.employee;
                    frm.set_value('to_employee', employee);
                }
            });
        } else {
            frm.set_value('to_employee', '');
            frappe.alert('You are making asset allocation without Asset Request');
        }
    },

    refresh: function(frm) {
        frm.dashboard.clear_headline();
        if (frm.doc.workflow_state === "Draft" && !frm.doc.hasOwnProperty('__islocal')) {
            // Set a persistent message at the top of the form
            frm.dashboard.set_headline("<b>Please click on \"Actions -> Submit\" to send your request for approval</b>", "red");
        }
    },

    onload: function(frm) {
        if (frm.doc.__islocal) {
            // Set a persistent message at the top of the form on load
            frm.dashboard.set_headline("<b>Caution: If Purpose is 'Transfer', Select only those assets that belong to your Branch/Location.</b>", "red");
        }
    }
});

frappe.ui.form.on('Asset Movement Item', {
    asset: function(frm, cdt, cdn) {
        var asset_movement_item = frappe.get_doc(cdt, cdn);
        var to_employee = frm.doc.to_employee;
        if(frm.doc.purpose=="Issue"){
         frappe.model.set_value(cdt, cdn, 'to_employee', to_employee);
         //frm.set_df_property('target_location', 'hidden', true);
        }
        if (frm.doc.transfer_to === 'Desk to Location (Store)') {
        // Loop through assets in the document
        $.each(frm.doc.assets || [], function(i, asset) {
                frappe.call({
                method: 'frappe.client.get_value',
                args: {
                        doctype: 'Location',
                        filters: { 'name': asset.source_location },
                        fieldname: ['parent_location']
                },
                callback: function(response) {
                        var target = response.message.parent_location;

                        // Set the 'target_location' using frappe.model.set_value
                        frappe.model.set_value(asset_movement_item.doctype, asset_movement_item.name, 'target_location', target);
                }
                });
        });
        }
    }
});


// frappe.ui.form.on('Asset Movement', {
// 	refresh: function (frm) {
// 		frm.set_query("asset", "assets", function () {
// 			const currentUser = frappe.session.user;
// 			const userLocation = frappe.db.get_value('User', currentUser).location;
// 			return {
// 				filters: {
// 					location: userLocation,
// 				}
// 			};
// 		});
// 	}
// });

