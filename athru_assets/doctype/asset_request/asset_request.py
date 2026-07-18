# Copyright (c) 2023, ATHRU Technologies Pvt Ltd and contributors
# For license information, please see license.txt

# Date: 01-Apr-2023
# Created By: shivanandb@ahrutec.com
# ATHRU Technologies pvt ltd
# Changes: Added send_notification_to_manager function
from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import now

# def set_asset_request_owner(doc, method):
#     if doc.owner == 'Administrator':
#         if doc.employee:
#             employee_email = frappe.get_value("Employee", doc.employee, "user_id")
#             if employee_email:
#                 doc.owner = employee_email
#                 doc.save()

from frappe.utils import cstr

# def asset_request_on_update(doc, event):
#     if doc.employee:
#         employee = frappe.get_doc("Employee", doc.employee)
#         if employee.reports_to:
#             manager = frappe.get_doc("Employee", employee.reports_to)
#             full_name_parts = []
#             if manager.first_name:
#                 full_name_parts.append(manager.first_name)
#             if manager.middle_name:
#                 full_name_parts.append(manager.middle_name)
#             if manager.last_name:
#                 full_name_parts.append(manager.last_name)
#             doc.reports_to_full_name = ' '.join(full_name_parts)
#         else:
#             doc.reports_to_full_name = ""
#         doc.save() 


def set_status_cancelled(doc, event):
    if doc.workflow_state == 'Draft Cancelled':
        doc.cancel()

def send_notification_to_manager(doc, method):
    if doc.workflow_state == "Approval Pending by Manager":
        employee_email = frappe.get_value("Employee", doc.employee, "user_id")
        employee_manager_id = frappe.get_value("Employee", doc.reports_to, "user_id")
        # define the recipient and message
        docname = doc.name
        recipient = employee_manager_id
        doctype = 'Asset Request'
        subject = "New Asset Request {0} by {1}".format(doc.name, doc.employee)
        message = "Asset Request {0} is sending by  {1} is waiting for your approval".format(doc.name,doc.employee)

# create a Notification Log document
        notification_log = frappe.get_doc({
            "doctype": "Notification Log",
            "docstatus": 0,
            "idx":0,
            "for_user": recipient,
            "subject": subject,
            "email_content": message,
            "timestamp": now(),
            "type": "Alert",
            "document_type":doctype,
            "document_name":docname,
            "from_user":employee_email
            })

    # save the Notification Log document
        notification_log.insert(ignore_permissions=True)
       

class AssetRequest(Document):
	pass










# #Optimize code
# # Copyright (c) 2023, ATHRU Technologies Pvt Ltd and contributors
# # For license information, please see license.txt

# # Date: 01-Apr-2023
# # Created By: shivanandb@ahrutec.com
# # ATHRU Technologies Pvt Ltd

# import frappe
# from frappe.model.document import Document
# from frappe.utils import now

# def asset_request_on_update(doc, event):
#     if doc.employee:
#         employee = frappe.get_doc("Employee", doc.employee)
#         manager = frappe.get_doc("Employee", employee.reports_to) if employee.reports_to else None
#         full_name_parts = [part for part in [manager.first_name, manager.middle_name, manager.last_name] if part]
#         doc.reports_to_full_name = ' '.join(full_name_parts) if full_name_parts else ""
#         doc.save()

# def set_status_cancelled(doc, event):
#     if doc.workflow_state == 'Draft Cancelled':
#         doc.cancel()

# class AssetRequest(Document):
#     pass













# # # /apps/bench/frappe/apps/athru_assets/athru_assets/athru_assets/doctype/asset_request/asset_request.py

# # import frappe

@frappe.whitelist()
def send_whatsapp_message(docname):
    # Get Asset Request document
    asset_request = frappe.get_doc("Asset Request", docname)

    # Check if the status is "Saved"
    if asset_request.status == "Pending":
        # Map fields to WhatsApp message
        label = asset_request.employee  # Assuming 'employee' is a field in the Asset Request document
        contact_no = asset_request.contact_no  # Use the correct field name for the custom email
        message = f"Document Name: {asset_request.name}\nDocument Creator: {asset_request.owner}"
        content_type = "text"
        type = "Incoming"

        try:
            # Create a new WhatsApp Message document
            whatsapp_message = frappe.get_doc({
                'doctype': 'WhatsApp Message',
                'label': label,
                'from': contact_no,  # Use the custom email field
                'message': message,
                'content_type': content_type,
                'status': 'Submitted',  # You can set the initial status as needed
                'type': 'Incoming',  # Set the type to "Incoming"
                'reference_doctype': 'Asset Request',
                'reference_name': asset_request.name,
                'type': type,
            })
            whatsapp_message.insert()

            frappe.msgprint('WhatsApp message created successfully!')

        except Exception as e:
            frappe.msgprint(f'Error: {str(e)}')
    else:
        frappe.msgprint('WhatsApp message is not created. Document status is not "Saved".')








# # # Message is sending to registered number only via Twilio wqorking perfectly


import frappe
import requests

@frappe.whitelist()
def send_text_message_using_twilio(phone_number, text_message):
    # Replace these values with your Twilio credentials
    account_sid = 'YOUR_TWILIO_ACCOUNT_SID'
    auth_token = '7af336e2b0c7f8eb5cb57e1632d12f34'
    twilio_phone_number = '+17606663134'

    twilio_api_url = f'https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json'

    try:
        # Send SMS message using Twilio API
        response = requests.post(
            twilio_api_url,
            auth=(account_sid, auth_token),
            data={
                'To': phone_number,
                'From': twilio_phone_number,
                'Body': text_message
            }
        )

        if response.status_code == 201:
            # return f"Hello {frappe.session.user},Message sent successfully. SID: {response.json().get('sid')}"
            return f"Hello {frappe.session.user},<br>Message sent successfully. SID: {response.json().get('sid')}"
            # return f"Hello {frappe.session.user},\nMessage sent successfully. SID: {response.json().get('sid')}"
        else:
            return f"Error sending message. Status Code: {response.status_code}, Error Message: {response.text}"

    except Exception as e:
        return f"Error: {str(e)}"











# # Code to delete the associated Asset Movement from an Asset Request document

import frappe

@frappe.whitelist()
def get_asset_movement(asset_request):
    asset_movement = frappe.get_value('Asset Movement', {'asset_request': asset_request}, 'name')
    return asset_movement

@frappe.whitelist()
def delete_asset_movement(asset_request, asset_movement):
    asset_movement_doc = frappe.get_doc("Asset Movement", asset_movement)

    if asset_movement_doc.asset_request == asset_request:
        frappe.delete_doc("Asset Movement", asset_movement)
        return True
    else:
        frappe.throw("Asset Movement is not associated with the specified Asset Request.")











# In athru_assets/athru_assets/doctype/asset_request/asset_request.py

import frappe

@frappe.whitelist()
def get_total_asset_movements(asset_request):
    # Your logic to get the total number of associated asset movements
    total_asset_movements = frappe.db.count('Asset Movement', {'asset_request': asset_request})
    return total_asset_movements




















# # # Validate Asset Name for multiple time in "items" table.

# # In your asset_request.py file

from frappe import _

def check_for_duplicate_assets(doc, method):
    item_groups = set()

    for item in doc.get("items", []):
        if item.item_group in item_groups:
            frappe.throw(_("Item Group <strong>{0}</strong> appears more than once in the Product table in row {1}.".format(item.item_group, item.idx)))

        item_groups.add(item.item_group)

        # Additional check for required_by date
        today = frappe.utils.nowdate()
        required_by_date = frappe.utils.getdate(item.required_by_date)

        if item.required_by_date and required_by_date < frappe.utils.getdate(today):
            frappe.throw(_("Required by date should be today or later for Item <strong>{0}</strong> in row {1}.".format(item.item_group, item.idx)))








# your_custom_app/your_custom_script.py
import frappe

@frappe.whitelist()
def get_total_asset_requests():
    # Get the current user's employee ID
    employee_id = frappe.db.get_value('Employee', {'user_id': frappe.session.user}, 'name')

    # Get the total number of asset requests by the current employee
    total_requests = frappe.db.count('Asset Request', {'employee': employee_id})

    return total_requests
