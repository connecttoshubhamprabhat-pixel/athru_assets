from __future__ import unicode_literals
import frappe
import re

def before_submit(doc, method):
    # Extract asset name from the Remark field using regular expression
    asset_name = extract_asset_name(doc.remark)

    if asset_name:
        # Update the asset_status to "Scrapped"
        frappe.db.set_value('Asset', asset_name, 'asset_status', 'Scrapped')
        frappe.db.set_value('Asset', asset_name, 'custodian_name', '')
        # frappe.db.set_value('Asset', asset_name, 'user_type', '')


def extract_asset_name(remark):
    # Use regular expression to find the asset name pattern
    match = re.search(r'Scrap Entry for asset\s+(.+)', remark, re.IGNORECASE)

    if match:
        return match.group(1)

    return None

def before_cancel(doc, method):
    # Extract asset name from the Remark field using regular expression
    asset_name = extract_asset_name(doc.remark)

    if asset_name:
        # Update the asset_status to "In Stock"
        frappe.db.set_value('Asset', asset_name, 'asset_status', 'In Stock')
        frappe.db.set_value('Asset', asset_name, 'user_type', 'User')

def onload(doc, method):
    # Check if the document is new
    if doc.is_new():
        # Add a welcome message for new documents along with the cleaned asset name
        asset_name = extract_asset_name(doc.remark)
        frappe.msgprint(f"Welcome! This is a custom script for Journal Entry. Asset Name: {asset_name}")
        
        # Update the asset's asset_status to "Scrapped"
        if asset_name:
            frappe.db.set_value('Asset', asset_name, 'asset_status', 'Scrapped')

    else:
        # Add a welcome message for existing documents along with the cleaned asset name
        asset_name = extract_asset_name(doc.remark)
        frappe.msgprint(f"Welcome back! This is a custom script for Journal Entry. Asset Name: {asset_name}")



