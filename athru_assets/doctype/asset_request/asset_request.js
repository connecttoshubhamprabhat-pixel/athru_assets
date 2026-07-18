frappe.ui.form.on('Asset Request', {
    
    refresh: function(frm) {
        if (frm.doc.workflow_state != "Draft") {
            if (frm.doc.status === "Saved") {
                switch (frm.doc.workflow_state) {
                    case "Approval Pending by Manager":
                    case "Approval Pending by Engineer IT":
                        frappe.db.set_value('Asset Request', frm.doc.name, 'status', 'Pending');
                        break;
                    case "Pending for Asset Allocation":
                        frappe.db.set_value('Asset Request', frm.doc.name, 'status', 'Ordered');
                        break;
                    case "Pending for Closure by Employee":
                        frappe.db.set_value('Asset Request', frm.doc.name, 'status', 'Assigned');
                        break;
                    case "Received":
                    case "Closed":
                        frappe.db.set_value('Asset Request', frm.doc.name, 'status', 'Received');
                        break;
                    default:
                        break;
                }
            }
        }        
        
		frm.dashboard.clear_headline();
        if (frm.doc.workflow_state === "Draft" && !frm.doc.hasOwnProperty('__islocal')) {
            // Set a persistent message at the top of the form
            frm.dashboard.set_headline("<b>Please click on \"Actions -> Submit\" to send your request for approval</b>", "red");
        }

		if (frm.doc.quantity <= 0) {
            frm.dashboard.add_comment("<b>Quantity should be greater than 0</b>", "red", true);
        }
        else {
            frm.doc.status='Saved';
        }
        //frm.page.clear_inner_btn_group();
        // Check if the Asset Request has Ordered state
        if (frm.doc.workflow_state === "Pending for Asset Allocation") {
            			// check if the current user has the "Employee" role
			var isEmployee = false;
			$.each(frappe.user_roles, function(i, role) {
				if (role === "Employee" |role === "ERP_Employees"| role ==="Employee Manager"){ 
				//if (role in ["Employee","Employee Manager"]) {
					isEmployee = true;
					return false;
				}
			});
            if (!isEmployee) {
		        if(frm.doc.assets_allocated===0){   
		            frm.dashboard.add_comment("<b>Please create an asset movement to allocate asset to employee. Once Asset movement is completed, you can close this request.</b>", "red", true);    
		        }
				
                frm.add_custom_button(__('Create Asset Movement'), function() {
                    let today = new Date();
                    var formattedDate1 = today.toISOString().slice(0,10);
                    var url = "/app/asset-movement/new-asset-movement-999?" + "asset_request=" + encodeURIComponent(frm.doc.name) + "&purpose=" + encodeURIComponent("Issue") + "&transaction_date=" + encodeURIComponent(formattedDate1) + "&to_employee=" + encodeURIComponent(frm.doc.employee);
                    var btn = $(this);
                    btn.removeClass('btn-primary');
                    btn.addClass('btn-danger');
                    window.open(url, '_blank');
                });
            }

            frappe.call({
                method: "frappe.client.get_value",
                args: {
                    doctype: "Asset Movement",
                    filters: { asset_request: frm.doc.name, workflow_state: "Closed" },
                    fieldname: "name"
                },
                async: false,
                callback: function(response) {
                    var asset_movement_name = response.message.name;
                    if (asset_movement_name && frm.doc.assets_allocated === 0) {
                        frappe.model.set_value(frm.doctype, frm.docname, 'assets_allocated', 1);
                        frm.save();
                    } else if (!asset_movement_name && frm.doc.assets_allocated === 1) {
                        frappe.model.set_value(frm.doctype, frm.docname, 'assets_allocated', 0);
                        frm.save();
                    }
                }
            });
        }       
        frm.add_custom_button(__('Go to List View'), function() {
            // Redirect to the List View of Asset Requests
            
            // Clear URL parameters
            var url = '/app/asset-request';
            var currentUrl = new URL(window.location.href);
            var params = currentUrl.searchParams;
            params.forEach(function(_, key) {
                params.delete(key);
            });
            url += currentUrl.hash;

            // Redirect to the List View of Asset Requests without filters
            window.location.href = url + '?filters=[]';;
        }); 
        

        // if (frm.doc.__islocal && frappe.session.user) {
        //     frappe.call({
        //         method: "frappe.client.get_value",
        //         args: {
        //             doctype: "Employee",
        //             filters: { user_id: frappe.session.user },
        //             fieldname: "name"
        //         },
        //         async: false,
        //         callback: function(response) {
        //             if (response.message && response.message.name) {
        //                 frm.set_value("employee", response.message.name);
        //             }
        //         }
        //     });
        // }
    },
    validate: function(frm){

        // if (frm.doc.__islocal && frappe.session.user) {
        //     frappe.call({
        //         method: "frappe.client.get_value",
        //         args: {
        //             doctype: "Employee",
        //             filters: { user_id: frappe.session.user },
        //             fieldname: "name"
        //         },
        //         async: false,
        //         callback: function(response) {
        //             if (response.message && response.message.name) {
        //                 frm.set_value("employee", response.message.name);
        //             }
        //         }
        //     });
        // }
    },
	employee: function(frm) { 
		var employee = frm.doc.employee; 
		if (employee) {
			frappe.call({ 
				method: 'frappe.client.get_value', 
				args: { 
					doctype: 'Employee', 
					filters: { 'name': employee }, 
					fieldname: ['reports_to'] 
				}, 
				callback: function(response) {
					var manager = response.message.reports_to;
					if (manager) {
						frappe.call({
							method: 'frappe.client.get_value',
							args: {
								doctype: 'Employee', 
								filters: { 'name': manager }, 
								fieldname: ['first_name', 'last_name'] 
							}, 
							callback: function(response) {
								var full_name = '';
								if (response.message.first_name) {
									full_name += response.message.first_name; 
									}
								if (response.message.last_name) {
									if (full_name !== '') {
										full_name += ' '; 
									} 
									full_name += response.message.last_name; 
								} 
								frm.set_value('reports_to_full_name', full_name);
								} 
							}); 
						} 
					else {
						frm.set_value('reports_to_full_name', ''); 
						frappe.msgprint('The selected employee does not have a manager assigned.'); 
						} 
					} 
				}); 
		} 
		else {			
				frm.set_value('reports_to_full_name', ''); 
			} 
	}
});




// // Filter Employee  by Employee's Manager and Fetch Current Emoloyee
frappe.ui.form.on('Asset Request', {
    refresh: function(frm) {
        if (frm.doc.__islocal && !frm.doc.for_other) {
            frappe.call({
                method: "frappe.client.get_value",
                args: {
                    doctype: "Employee",
                    filters: { user_id: frappe.session.user },
                    fieldname: ["name"]
                },
                callback: function(response) {
                    if (response.message && response.message.name) {
                        var currentUserName = response.message.name;

                        frm.set_query('employee', function(doc) {
                            return {
                                filters: [
                                    ['Employee', 'reports_to', '=', currentUserName]
                                ]
                            };
                        });

                        // Set the manager's name in the "employee" field
                        frm.set_value('employee', currentUserName);
                    }
                }
            });
        }
    }
});





// // /apps/bench/frappe/apps/athru_assets/athru_assets/athru_assets/doctype/asset_request/asset_request.js

// frappe.ui.form.on('Asset Request', {
//     refresh: function (frm) {
//         if (frm.doc.workflow_state === 'Approval Pending by Manager') {
//         frm.add_custom_button(__('Send WhatsApp Message'), function () {
//             frappe.call({
//                 method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_whatsapp_message',
//                 args: {
//                     docname: frm.doc.name
//                 },
//                 callback: function (r) {
//                     // Handle the response if needed
//                 }
//             });
//         });
//     }
// }
// });







// // Message is sending via Twilio API

// frappe.ui.form.on('Asset Request', {
//     refresh: function (frm) {
//         // Check if the workflow state is 'Approval Pending by Manager'
//         if (frm.doc.workflow_state === 'Approval Pending by Manager' && frappe.user.has_role('Engineer IT')) {

//             // Add the custom button
//             frm.page.set_primary_action(__('Send Message'), function () {
//                 // Prompt for phone number and text message
//                 frappe.prompt([
//                     {
//                         label: __('Enter Phone Number'),
//                         fieldname: 'phone_number',
//                         fieldtype: 'Data',
//                         reqd: 1
//                     },
//                     {
//                         label: __('Enter Text Message'),
//                         fieldname: 'text_message',
//                         fieldtype: 'Text',
//                         reqd: 1
//                     }
//                 ], function (values) {
//                     // Handle the response
//                     sendTextMessageUsingTwilio(frm, values.phone_number, values.text_message);
//                 }, __('Enter Phone Number and Text Message'));
//             });
//         }
//     }
// });

// function sendTextMessageUsingTwilio(frm, phoneNumber, textMessage) {
//     // Add logic to send the text message using Twilio
//     frappe.call({
//         method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_text_message_using_twilio',
//         args: {
//             phone_number: phoneNumber,
//             text_message: textMessage
//         },
//         callback: function (r) {
//             frappe.msgprint(r.message);
//         }
//     });
// }









// // Working prpoerly


// frappe.ui.form.on('Asset Request', {
//     refresh: function (frm) {
//         // Check if the workflow state is 'Approval Pending by Manager'
//         if (frm.doc.workflow_state === 'Approval Pending by Manager' && frappe.user.has_role('Engineer IT')) {

//             // Add the custom button
//             frm.page.set_primary_action(__('Send Message'), function () {
//                 // Get the employee contact number from the document
//                 var employeeContactNumber = frm.doc.contact_no;

//                 // Prompt for phone number and text message
//                 frappe.prompt([
//                     {
//                         label: __('Enter Phone Number'),
//                         fieldname: 'phone_number',
//                         fieldtype: 'Data',
//                         reqd: 1,
//                         default: employeeContactNumber  // Set the default value
//                     },
//                     {
//                         label: __('Enter Text Message'),
//                         fieldname: 'text_message',
//                         fieldtype: 'Text',
//                         reqd: 1
//                     }
//                 ], function (values) {
//                     // Handle the response
//                     sendTextMessageUsingTwilio(frm, values.phone_number, values.text_message);
//                 }, __('Enter Phone Number and Text Message'));
//             });
//         }
//     }
// });

// function sendTextMessageUsingTwilio(frm, phoneNumber, textMessage) {
//     // Add logic to send the text message using Twilio
//     frappe.call({
//         method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_text_message_using_twilio',
//         args: {
//             phone_number: phoneNumber,
//             text_message: textMessage
//         },
//         callback: function (r) {
//             frappe.msgprint(r.message);
//         }
//     });
// }
















// // Another action button added to send message 

// frappe.ui.form.on('Asset Request', {
//     refresh: function (frm) {
//         // Check if the workflow state is 'Approval Pending by Manager'
//         if (frm.doc.workflow_state === 'Approval Pending by Manager' && frappe.user.has_role('Engineer IT')) {
//             // Add the custom "Send Message" button
//             frm.add_custom_button(__('Send Message'), function () {
//                 // Prompt for phone number and text message
//                 frappe.prompt([
//                     {
//                         label: __('Enter Phone Number'),
//                         fieldname: 'phone_number',
//                         fieldtype: 'Data',
//                         reqd: 1
//                     },
//                     {
//                         label: __('Enter Text Message'),
//                         fieldname: 'text_message',
//                         fieldtype: 'Text',
//                         reqd: 1
//                     }
//                 ], function (values) {
//                     // Handle the response
//                     sendTextMessageUsingTwilio(frm, values.phone_number, values.text_message);
//                 }, __('Enter Phone Number and Text Message'));

//                 // Move the "Send Message" button to the left
//                 $('.modal-dialog .modal-footer .btn-primary').css('float', 'left');
//             }, __('Actions'));
//         }
//     }
// });

// function sendTextMessageUsingTwilio(frm, phoneNumber, textMessage) {
//     // Add logic to send the text message using Twilio
//     frappe.call({
//         method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_text_message_using_twilio',
//         args: {
//             phone_number: phoneNumber,
//             text_message: textMessage
//         },
//         callback: function (r) {
//             frappe.msgprint(r.message);
//         }
//     });
// }












// // Working perfectly but Number is not prefetching in Mobile number field in form



// frappe.ui.form.on('Asset Request', {
//     refresh: function (frm) {
//         // Check if the workflow state is 'Approval Pending by Manager'
//         if (frm.doc.workflow_state === 'Approval Pending by Manager' && frappe.user.has_role('Engineer IT')) {
//             // Add the custom button group
//             frm.add_custom_button(__('Send Message'), function () {
//                 // Prompt for phone number and text message
//                 frappe.prompt([
//                     {
//                         label: __('Enter Phone Number'),
//                         fieldname: 'phone_number',
//                         fieldtype: 'Data',
//                         reqd: 1
//                     },
//                     {
//                         label: __('Enter Text Message'),
//                         fieldname: 'text_message',
//                         fieldtype: 'Text',
//                         reqd: 1
//                     }
//                 ], function (values) {
//                     // Handle the response
//                     sendTextMessageUsingTwilio(frm, values.phone_number, values.text_message);
//                 }, __('Enter Phone Number and Text Message'));

//                 // Move the "Send Message" button to the left
//                 $('.modal-dialog .modal-footer .btn-primary').css('float', 'left');
//             }, __('Actions'));

//             // Add the custom "Send WhatsApp Message" button to the group
//             frm.add_custom_button(__('Send WhatsApp Message'), function () {
//                 frappe.call({
//                     method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_whatsapp_message',
//                     args: {
//                         docname: frm.doc.name
//                     },
//                     callback: function (r) {
//                         // Handle the response if needed
//                     }
//                 });
//             }, __('Actions'));
//         }
//     }
// });

// function sendTextMessageUsingTwilio(frm, phoneNumber, textMessage) {
//     // Add logic to send the text message using Twilio
//     frappe.call({
//         method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_text_message_using_twilio',
//         args: {
//             phone_number: phoneNumber,
//             text_message: textMessage
//         },
//         callback: function (r) {
//             frappe.msgprint(r.message);
//         }
//     });
// }











frappe.ui.form.on('Asset Request', {
    refresh: function (frm) {
        // Check if the workflow state is 'Approval Pending by Engineer IT'
        if (frm.doc.workflow_state === 'Approval Pending by Engineer IT' && frappe.user.has_role('Engineer IT')) {
            // Add the custom button group
            frm.add_custom_button(__('Send Message'), function () {
                // Fetch the value of "employee_contact_number" from the doc
                var employeeContactNumber = frm.doc.contact_no;

                // Add +91 prefix if not already present
                if (employeeContactNumber && !employeeContactNumber.startsWith('+91')) {
                    employeeContactNumber = '+91' + employeeContactNumber;
                }

                // Prompt for phone number and text message
                frappe.prompt([
                    {
                        label: __('Enter Phone Number'),
                        fieldname: 'phone_number',
                        fieldtype: 'Data',
                        reqd: 1,
                        default: employeeContactNumber || ''  // Set the default value
                    },
                    {
                        label: __('Enter Text Message'),
                        fieldname: 'text_message',
                        fieldtype: 'Text',
                        reqd: 1
                    }
                ], function (values) {
                    // Handle the response
                    sendTextMessageUsingTwilio(frm, values.phone_number, values.text_message);
                }, __('Enter Phone Number and Text Message'));

                // Move the "Send Message" button to the left
                $('.modal-dialog .modal-footer .btn-primary').css('float', 'left');
            }, __('Send Message'));

            // Add the custom "Send WhatsApp Message" button to the group
            frm.add_custom_button(__('Send WhatsApp Message'), function () {
                frappe.call({
                    method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_whatsapp_message',
                    args: {
                        docname: frm.doc.name
                    },
                    callback: function (r) {
                        // Handle the response if needed
                    }
                });
            }, __('Send Message'));
        }
    }
});

function sendTextMessageUsingTwilio(frm, phoneNumber, textMessage) {
    // Add logic to send the text message using Twilio
    frappe.call({
        method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_text_message_using_twilio',
        args: {
            phone_number: phoneNumber,
            text_message: textMessage
        },
        callback: function (r) {
            frappe.msgprint(r.message);
        }
    });
}




















// make_custom_buttons: function(frm) {
//     if (frm.doc.docstatus==0) {
//         frm.add_custom_button(__("Bill of Materials"),
//             () => frm.events.get_items_from_bom(frm), __("Get Items From"));
//     }




//  // Code to delete the associated Asset Movement from an Asset Request document


// frappe.ui.form.on('Asset Request', {
//     // make_custom_buttons: function(frm) {
//     refresh: function (frm) {
//         frm.add_custom_button(__('Delete Asset Movement'), function () {
//             frm.events.delete_asset_movement(frm);
//         });
//     },

//     delete_asset_movement: function (frm) {
//         var asset_request = frm.doc.name;

//         frappe.call({
//             method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.get_asset_movement',
//             args: {
//                 'asset_request': asset_request
//             },
//             callback: function (r) {
//                 if (r.message) {
//                     var asset_movement = r.message;
//                     frappe.confirm(
//                         __('Are you sure you want to delete the Asset Movement with name "<strong>{0}</strong>"?', [asset_movement]),
//                         function () {
//                             frappe.call({
//                                 method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.delete_asset_movement',
//                                 args: {
//                                     'asset_request': asset_request,
//                                     'asset_movement': asset_movement
//                                 },
//                                 callback: function (r) {
//                                     if (r.message) {
//                                         frappe.msgprint(__('Asset Movement "<strong>{0}</strong>" deleted successfully.', [asset_movement]));
//                                         frm.reload_doc();
//                                     }
//                                 }
//                             });
//                         }
//                     );
//                 } else {
//                     frappe.msgprint(__('No associated Asset Movement found.'));
//                 }
//             }
//         });
//     }
// });




















// // // // // // // // Alternative code for Asset Movement 


frappe.ui.form.on('Asset Request', {
    refresh: function (frm) {
        frm.add_custom_button(__('Delete Asset Movement'), function () {
            frm.events.delete_asset_movement(frm);
        });
    },

    delete_asset_movement: function (frm) {
        var asset_request = frm.doc.name;

        frappe.call({
            method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.get_asset_movement',
            args: {
                'asset_request': asset_request
            },
            callback: function (r) {
                if (r.message) {
                    var asset_movement = r.message;
                    var confirmation_message = __('Are you sure you want to delete the Asset Movement with name "{0}"?', [asset_movement]);

                    // Add a hyperlink to the asset movement name
                    var link = frappe.utils.get_form_link('Asset Movement', asset_movement);
                    confirmation_message += `<br><br><a href="${link}" target="_blank">${asset_movement}</a>`;

                    frappe.confirm(confirmation_message, function () {
                        frappe.call({
                            method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.delete_asset_movement',
                            args: {
                                'asset_request': asset_request,
                                'asset_movement': asset_movement
                            },
                            callback: function (r) {
                                if (r.message) {
                                    frappe.msgprint(__('Asset Movement "{0}" deleted successfully.', [asset_movement]));
                                    frm.reload_doc();
                                }
                            }
                        });
                    });
                } else {
                    frappe.msgprint(__('No associated Asset Movement found.'));
                }
            }
        });
    }
});
















// frappe.ui.form.on('Asset Request', {
//     refresh: function (frm) {
//         // Load the total number of associated asset movement documents
//         frm.events.get_total_asset_movements(frm);
//     },

//     get_total_asset_movements: function (frm) {
//         var asset_request = frm.doc.name;

//         frappe.call({
//             method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.get_total_asset_movements',
//             args: {
//                 'asset_request': asset_request
//             },
//             callback: function (r) {
//                 if (r.message) {
//                     frm.doc.total_asset_movements = r.message;
//                     frm.refresh_field('total_asset_movements');

//                     // Update the button label and position
//                     frm.add_custom_button(__('Delete Asset Movement ({0})', [frm.doc.total_asset_movements]), function () {
//                         frm.events.delete_asset_movement(frm);
//                     }, __("Deelete Asset Movement"));
//                 }
//             }
//         });
//     },

//     delete_asset_movement: function (frm) {
//         var asset_request = frm.doc.name;

//         frappe.call({
//             method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.get_asset_movement',
//             args: {
//                 'asset_request': asset_request
//             },
//             callback: function (r) {
//                 if (r.message) {
//                     var asset_movement = r.message;
//                     var confirmation_message = __('Are you sure you want to delete the Asset Movement with name "{0}"?', [asset_movement]);

//                     // Add a hyperlink to the asset movement name
//                     var link = frappe.utils.get_form_link('Asset Movement', asset_movement);
//                     confirmation_message += `<br><br><a href="${link}" target="_blank">${asset_movement}</a>`;

//                     frappe.confirm(confirmation_message, function () {
//                         frappe.call({
//                             method: 'athru_assets.athru_assets.doctype.asset_request.asset_request.delete_asset_movement',
//                             args: {
//                                 'asset_request': asset_request,
//                                 'asset_movement': asset_movement
//                             },
//                             callback: function (r) {
//                                 if (r.message) {
//                                     frappe.msgprint(__('Asset Movement "{0}" deleted successfully.', [asset_movement]));

//                                     // Update the total number of associated asset movement documents
//                                     frm.events.get_total_asset_movements(frm);

//                                     frm.reload_doc();
//                                 }
//                             }
//                         });
//                     });
//                 } else {
//                     frappe.msgprint(__('No associated Asset Movement found.'));
//                 }
//             }
//         });
//     }
// });













// // //  script is clearing field value if required_qty is o or less than 0 // // // // // // 


frappe.ui.form.on('Asset Request Item', {
    required_qty: function(frm, cdt, cdn) {
        var item = locals[cdt][cdn];
        var parsedQty = parseInt(item.required_qty);

        if (isNaN(parsedQty) || parsedQty <= 0) {
            // frappe.msgprint(__('Quantity must be a positive integer. Please enter a valid quantity.'));
            frappe.model.set_value(item.doctype, item.name, 'required_qty', '');
            frm.fields_dict['required_qty'].grid.refresh();
            frappe.validated = false;
        }
    }
});























