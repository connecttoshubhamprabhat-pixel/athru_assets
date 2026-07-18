frappe.ui.form.on('Asset Movement', {
    purpose: function(frm) {
        if (frappe.get_route()[0] !== 'Form' || frappe.get_route()[1] !== 'Asset') {
            // Not coming from an Asset document, refresh the Asset Movement Item table
            frm.doc.assets.forEach(function(row) {
                frappe.model.set_value(row.doctype, row.name, 'asset', '');
                frappe.model.set_value(row.doctype, row.name, 'from_employee', '');
                frappe.model.set_value(row.doctype, row.name, 'source_location', '');
                frappe.model.set_value(row.doctype, row.name, 'target_location', '');
                frappe.model.set_value(row.doctype, row.name, 'to_employee', '');
            });
            frm.refresh_field('assets');
        }
    },

    transfer_to: function(frm) {
        if (frappe.get_route()[0] !== 'Form' || frappe.get_route()[1] !== 'Asset') {
            // Not coming from an Asset document, refresh the Asset Movement Item table
            frm.doc.assets.forEach(function(row) {
                frappe.model.set_value(row.doctype, row.name, 'asset', '');
                frappe.model.set_value(row.doctype, row.name, 'from_employee', '');
                frappe.model.set_value(row.doctype, row.name, 'source_location', '');
                frappe.model.set_value(row.doctype, row.name, 'target_location', '');
                frappe.model.set_value(row.doctype, row.name, 'to_employee', '');
            });
            frm.refresh_field('assets');
        }
    },

    setup: (frm) => {


        // frm.set_indicator_formatter('asset',
		// 	function(doc) { return (doc.asset.asset_quantity <= '0') ? "purple" : "green"; });

            // frappe.call({
            //     method: 'frappe.client.get_value',
            //     args: {
            //         doctype: 'User',
            //         fieldname: 'location',
            //         filters: { name: frappe.session.user }
            //     },
            //     callback: function(response) {
            //         if (response.message && response.message.location) {
            //             const userLocation = response.message.location;
    
            //             // Set the query for the 'asset' field with the user's location and additional filters
            //             frm.set_query("asset", "assets", function(doc, cdt, cdn) {
            //                 const filters = {
            //                     status: ["not in", ["Draft", "Cancelled", "Scrapped"]],
            //                     // location: userLocation,
            //                 };
    
            //                 if (frm.doc.purpose === 'Issue') {
            //                     filters.custodian = "";
            //                     filters.asset_status = 'In Stock';
            //                 // }  else if (frm.doc.purpose === 'Receipt'&& ! frm.doc.asset_request &&  !frm.doc.asset_request_employee) {
            //                 //     filters.custodian = ['!=', ''];
            //                 //     filters.asset_status = 'Allocated';
            //                 //     // filters.user_type = 'User';     
            //                 // }  else if (frm.doc.purpose === 'Receipt' && frm.doc.asset_request && frm.doc.asset_request_employee) {
            //                 //     filters.custodian = doc.asset_request_employee;
            //                 //     filters.asset_status = 'Allocated';
            //                 // }  else if (frm.doc.purpose === 'Receipt' && frm.doc.asset_request && frm.doc.asset_request_employee) {
            //                 //     filters.custodian = doc.asset_request_employee;
            //                 //     filters.asset_status = 'Allocated';
            //                 }  else if (frm.doc.purpose === 'Receipt') {
            //                     // filters.custodian = ['!=', ''];
            //                     filters.custodian = ["not in", ""];
            //                     filters.asset_status = 'Allocated';
            //                     filters.user_type = 'User';
            //                     // filters.user_type = 'User';                               
            //                 // } else if (frm.doc.asset_request ) {
            //                 //     // filters.custodian = ['!=', ''];
            //                 //     workflow_state: ["not in", ["Draft", "Cancelled", "Rejected"]]
            //                 //     // filters.user_type = 'User';                               
            //                 } else if (frm.doc.purpose === 'Transfer') {
            //                     if (
            //                         frm.doc.transfer_to === 'Location to Location' ||
            //                         frm.doc.transfer_to === 'Location (Store) to Desk'
            //                     ) {
            //                         filters.custodian = '';
            //                         filters.asset_status = 'In Stock';
            //                     } else if (frm.doc.transfer_to === 'Desk to Location (Store)') {
            //                         filters.user_type = 'Not User';
            //                         filters.asset_status = 'Allocated';
            //                     }
            //                 }

            //             });
            //         }
            //     }
            // });















            frappe.call({
                method: 'frappe.client.get_value',
                args: {
                    doctype: 'User',
                    fieldname: 'location',
                    filters: { name: frappe.session.user }
                },
                callback: function(response) {
                    if (response.message && response.message.location) {
                        const userLocation = response.message.location;
            
                        // Set the query for the 'asset' field with the user's location and additional filters
                        frm.fields_dict['assets'].grid.get_field('asset').get_query = function(doc, cdt, cdn) {
                            const filters = {
                                status: ["not in", ["Draft", "Cancelled", "Scrapped"]],
                                // location: userLocation,
                            };
            
                            if (frm.doc.purpose === 'Issue') {
                                filters.custodian = "";
                                filters.asset_status = 'In Stock';
                            } else if (frm.doc.purpose === 'Receipt') {
                                filters.custodian = ["not in", ""];
                                filters.asset_status = 'Allocated';
                                filters.user_type = 'User';
                            } else if (frm.doc.purpose === 'Transfer') {
                                if (
                                    frm.doc.transfer_to === 'Location to Location' ||
                                    frm.doc.transfer_to === 'Location (Store) to Desk'
                                ) {
                                    filters.custodian = '';
                                    filters.asset_status = 'In Stock';
                                } else if (frm.doc.transfer_to === 'Desk to Location (Store)') {
                                    filters.user_type = 'Not User';
                                    filters.asset_status = 'Allocated';
                                }
                            }
            
                            // Construct additional filter dynamically/ Filter already selected assets in Asset Movement
                            var d = locals[cdt][cdn];
                            var selectedAssets = frm.doc.assets
                                .filter(row => row.asset && row.name !== d.name)
                                .map(row => row.asset);
            
                            if (selectedAssets.length > 0) {
                                filters['name'] = ['not in', selectedAssets];
                            }
            
                            return { filters };
                        };
                    }
                }
            });
            
            
            
            
            
            
            
            



































        frm.set_query("source_location", "assets", () => {
                const filters = {};
                if (frm.doc.purpose === 'Transfer') {
                    if (frm.doc.transfer_to === 'Location to Location' || frm.doc.transfer_to === 'Location (Store) to Desk') {
                        // Filter to show locations with no value in "parent_location" field
                        filters.parent_location = '';
                    } else if (frm.doc.transfer_to === 'Desk to Location (Store)') {
                        // Filter to show locations with a "parent_location" value
                        filters.parent_location = ['!=', ''];
                    } 
                }
                return { filters };
            });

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
                else if (frm.doc.purpose === 'Receipt') {
                        filters.parent_location='';
                }
                else if (frm.doc.purpose === 'Issue') {
                        filters.location=['!=',''];
                        filters.parent_location = ['!=', ''];
                }
                return { filters };
            });

        frm.set_query("from_employee", "assets", () => {
                const filters = {};
                if (frm.doc.purpose === 'Issue' || frm.doc.purpose === 'Transfer') {
                        filters.employee=''
                }
                return { filters };
            });

        frm.set_query("to_employee", "assets", () => {
                const filters = {};
                if (frm.doc.purpose === 'Transfer') {
                        filters.employee=''
                }
                else if (frm.doc.purpose === 'Receipt') {
                        filters.employee=''
                }
                return { filters };
            });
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
        else if(frm.doc.purpose=="Receipt"){
         frappe.model.set_value(cdt, cdn, 'target_location', asset_movement_item.source_location);       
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











// // Clearing the duplicate value in Assets Table in Asset Movement Doctype working properly without error

// frappe.ui.form.on('Asset Movement Item', {
//     asset: function(frm, cdt, cdn) {
//         var row = locals[cdt][cdn];
//         var asset = row.asset;

//         // Fields to be cleared on duplicate asset
//         var fieldsToClear = ['asset','source_location', 'from_employee', 'asset_name', 'target_location', 'to_employee'];

//         // Check for duplicate assets
//         var isDuplicate = false;
//         frm.doc.assets.forEach(function(existingRow) {
//             if (existingRow.asset === asset && row.name !== existingRow.name) {
//                 isDuplicate = true;
//                 return false; // Stop further iteration
//             }
//         });

//         if (isDuplicate) {
//             frappe.msgprint({
//                 title: __('Duplicate Asset'),
//                 indicator: 'red',
//                 message: __('Asset <strong>{0}</strong> already exists in another row.', [asset]),
//             });

//             // Clear specified fields
//             fieldsToClear.forEach(function(field) {
//                 frappe.model.set_value(cdt, cdn, field, '');
//             });

//             // Refresh the form view
//             refresh_field('assets');

//             // Prevent saving
//             frappe.validated = false;
//         }
//     }
// });

// // Welcome message
// frappe.ui.form.on('Asset Movement', {
//     onload: function(frm) {
//         frappe.msgprint(__('Welcome to Asset Movement!'));
//     }
// });




















// // Deleting the row of dupliucate value in Assets Table in Asset Movement Doctype working properly without error


frappe.ui.form.on('Asset Movement Item', {
    asset: function(frm, cdt, cdn) {
        var row = locals[cdt][cdn];
        var asset = row.asset;

        // Check for duplicate assets
        var isDuplicate = frm.doc.assets.some(function(existingRow) {
            return existingRow.asset === asset && row.name !== existingRow.name;
        });

        if (isDuplicate) {
            frappe.msgprint({
                title: __('Duplicate Asset'),
                indicator: 'red',
                message: __('Asset <strong>{0}</strong> already exists in another row. Deleting the current row.', [asset]),
            });

            // Clear values of the current row
            frappe.model.clear_doc(cdt, cdn);

            // Refresh the form view
            refresh_field('assets');

            // Prevent saving
            frappe.validated = false;
        }
    }
});

















// // // this script is fetchnig the "branch_location" field value of selected assets in the assets table when doc.purpose is "Receipt"

frappe.ui.form.on('Asset Movement Item', {
    asset: function(frm, cdt, cdn) {
        var child = locals[cdt][cdn];

        // Check if the document's purpose is "Receipt" and the asset field is not empty
        if (frm.doc.purpose === "Receipt" && child.asset) {
            // Fetch the asset document
            frappe.call({
                method: 'frappe.client.get',
                args: {
                    doctype: 'Asset',
                    name: child.asset,
                },
                callback: function(response) {
                    if (response.message) {
                        // Set the target_location field to the branch_location of the asset
                        frappe.model.set_value(cdt, cdn, 'target_location', response.message.branch_location);
                    }
                }
            });
        }
    }
});

















// // // // // // // // Below Script is validatig the asset if doc.purpose is 'Issue'

// frappe.ui.form.on('Asset Movement', {
//     onload: function(frm) {
//         handleAssetValidation(frm);
//     },
//     on_update: function(frm) {
//         handleAssetValidation(frm);
//     },
//     before_submit: function(frm) {
//         handleAssetValidation(frm);
//     }
// });

// frappe.ui.form.on('Asset Movement Item', {
//     asset: function(frm, cdt, cdn) {
//         handleAssetValidation(frm);
//     }
// });

// function handleAssetValidation(frm) {
//     if (frm.doc.purpose === 'Issue' && frm.doc.docstatus !== 1 && frm.doc.docstatus !== 2 && frm.doc.workflow_state !== 'Rejected') {
//         frm.doc.assets.forEach(function(asset, index) {
//             if (asset.asset) {
//                 frappe.call({
//                     method: 'frappe.client.get_value',
//                     args: {
//                         doctype: 'Asset',
//                         filters: { 'name': asset.asset },
//                         fieldname: ['asset_status', 'user_type', 'status', 'custodian']
//                     },
//                     async: false,
//                     callback: function(response) {
//                         var assetStatus = response.message.asset_status;
//                         var userType = response.message.user_type;
//                         var status = response.message.status;
//                         var custodian = response.message.custodian;

//                         var assetName = asset.asset;
//                         var reasons = [];

//                         if (assetStatus !== 'In Stock') {
//                             reasons.push('VS Code Asset is not in stock.');
//                         }

//                         if (userType === 'User' || userType === 'Not User') {
//                             reasons.push('VS Code Asset has a user assigned.');
//                         }

//                         if (status !== 'Submitted') {
//                             reasons.push('VS Code Asset is not submitted.');
//                         }

//                         if (custodian !== null && custodian !== '') {
//                             reasons.push('VS Code Asset has a custodian assigned.');
//                         }

//                         if (reasons.length > 0) {
//                             frappe.msgprint({
//                                 title: __('Message'),
//                                 indicator: 'red',
//                                 message: __('Row {0}: The selected asset "{1}" cannot be processed due to the following reasons: {2}', [index + 1, assetName, reasons.join(', ')])
//                             });
//                             frappe.validated = false;

//                             // Clear the fields of the current row
//                             clearRowFields(frm, 'Asset Movement Item', asset.name);
//                         }
//                     }
//                 });
//             }
//         });
//     }
// }

// function clearRowFields(frm, doctype, docname) {
//     var fields_to_clear = frm.doc.__islocal ? ['asset', 'source_location', 'from_employee', 'target_location', 'to_employee'] :
//         ['asset', 'source_location', 'from_employee', 'target_location', 'to_employee'];

//     fields_to_clear.forEach(function(field) {
//         frappe.model.set_value(doctype, docname, field, '');
//     });

//     frm.refresh_field('assets');
// }


















// // // // // // // // Below Script is validating the asset if doc.purpose is 'Receipt' and 'Issue'



















frappe.ui.form.on('Asset Movement', {
    onload: function(frm) {
        handleAssetValidation(frm);
    },
    on_update: function(frm) {
        handleAssetValidation(frm);
    },
    before_submit: function(frm) {
        handleAssetValidation(frm);
    },
    purpose: function(frm) {
        handleAssetValidation(frm);
    }
});

frappe.ui.form.on('Asset Movement Item', {
    asset: function(frm, cdt, cdn) {
        handleAssetValidation(frm);
    }
});

function handleAssetValidation(frm) {
    var isIssue = frm.doc.purpose === 'Issue';
    var isReceipt = frm.doc.purpose === 'Receipt';

    if ((isIssue || isReceipt) && frm.doc.docstatus !== 1 && frm.doc.docstatus !== 2 && frm.doc.workflow_state !== 'Rejected' && frm.doc.workflow_state !== 'Approval Pending by Manager IT' && frm.doc.workflow_state !== 'Pending for Asset Movement') {
        frm.doc.assets.forEach(function(asset, index) {
            if (asset.asset) {
                frappe.call({
                    method: 'frappe.client.get_value',
                    args: {
                        doctype: 'Asset',
                        filters: { 'name': asset.asset },
                        fieldname: ['asset_status', 'user_type', 'status', 'custodian']
                    },
                    async: false,
                    callback: function(response) {
                        var assetStatus = response.message.asset_status;
                        var userType = response.message.user_type;
                        var status = response.message.status;
                        var custodian = response.message.custodian;

                        var assetName = asset.asset;
                        var reasons = [];

                        if (isIssue) {
                            if (assetStatus !== 'In Stock') {
                                reasons.push('VS Code Asset is not in stock.');
                            }

                            if (userType === 'User' || userType === 'Not User') {
                                reasons.push('VS Code Asset has a user assigned.');
                            }

                            if (status !== 'Submitted') {
                                reasons.push('VS Code Asset is not submitted.');
                            }

                            if (custodian !== null && custodian !== '') {
                                reasons.push('VS Code Asset has a custodian assigned.');
                            }
                        }

                        if (isReceipt) {
                            if (assetStatus !== 'Allocated') {
                                reasons.push('VS Code Asset is not allocated.');
                            }

                            if (userType !== 'User') {
                                reasons.push('VS Code Asset does not have the user type "User".');
                            }

                            if (custodian === null || custodian === '') {
                                reasons.push('VS Code Asset does not have a custodian assigned.');
                            }

                            if (status !== 'Submitted') {
                                reasons.push('VS Code Asset is not submitted.');
                            }
                        }

                        if (reasons.length > 0) {
                            frappe.msgprint({
                                title: __('Error'),
                                indicator: 'red',
                                message: __('Row {0}: The selected asset "{1}" cannot be processed due to the following reasons: {2}', [index + 1, assetName, reasons.join(', ')])
                            });
                            frappe.validated = false;

                            // Clear the fields of the current row
                            clearRowFields(frm, 'Asset Movement Item', asset.name);
                        }
                    }
                });
            }
        });
    }
}

function clearRowFields(frm, doctype, docname) {
    var fields_to_clear = frm.doc.__islocal ? ['asset', 'source_location', 'from_employee', 'target_location', 'to_employee'] :
        ['asset', 'source_location', 'from_employee', 'target_location', 'to_employee'];

    fields_to_clear.forEach(function(field) {
        frappe.model.set_value(doctype, docname, field, '');
    });

    frm.refresh_field('assets');
}
















frappe.ui.form.on('Asset Movement Item', {
    to_employee: function(frm, cdt, cdn) {
        handleEmployeeVerification(frm, cdt, cdn);
    },
    asset_request: function(frm, cdt, cdn) {
        handleEmployeeVerification(frm, cdt, cdn);
    }
});

function handleEmployeeVerification(frm, cdt, cdn) {
    var assetMovementItem = locals[cdt][cdn];
    var toEmployee = assetMovementItem.to_employee;

    if (toEmployee && frm.doc.asset_request) {
        frappe.call({
            method: 'frappe.client.get_value',
            args: {
                doctype: 'Asset Request',
                filters: { 'name': frm.doc.asset_request },
                fieldname: ['employee']
            },
            async: false,
            callback: function(response) {
                var assetRequestEmployee = response.message.employee;

                if (toEmployee !== assetRequestEmployee) {
                    frappe.msgprint({
                        title: __('Error'),
                        indicator: 'red',
                        message: __('To Employee does not match the employee in the linked Asset Request.')
                    });
                    frappe.model.set_value(cdt, cdn, 'to_employee', '');  // Clear the 'to_employee' field
                    frm.refresh_field('assets');
                }
            }
        });
    }
}





































frappe.ui.form.on('Asset Movement', {
    refresh: function(frm) {
        // Trigger the function on form refresh
        toggleToEmployeeReadOnly(frm);
    },

    asset_request: function(frm) {
        // Trigger the function when the asset_request field changes
        toggleToEmployeeReadOnly(frm);
    },

    assets_add: function(frm) {
        // Trigger the function when a new row is added to the assets table
        toggleToEmployeeReadOnly(frm);
    },

    to_employee: function(frm, cdt, cdn) {
        // Trigger the function when the to_employee field changes in the assets table
        toggleToEmployeeReadOnly(frm, cdt, cdn);
    }
});

function toggleToEmployeeReadOnly(frm, cdt, cdn) {
    // Check if asset_request field has any value
    var assetRequestValue = frm.doc.asset_request;

    // Iterate over assets table rows
    frm.doc.assets.forEach(function(row) {
        // Set the read-only property of to_employee field based on the asset_request value
        frm.fields_dict['assets'].grid.get_field('to_employee').get_query = function(doc, cdt, cdn) {
            return {
                filters: {
                    "asset_request": assetRequestValue
                }
            };
        };
        frm.fields_dict['assets'].grid.toggle_enable('to_employee', !assetRequestValue);
    });
}

