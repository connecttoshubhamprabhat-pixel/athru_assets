# import frappe
# from datetime import date, datetime

# @frappe.whitelist()
# def validate_asset_request_item(doc, method):
#     zero_qty_items = []
#     required_dates = []

#     for item in doc.items:
#         if item.required_qty <= 0:
#             zero_qty_items.append(item.item_group)

#         required_by_date = item.required_by_date
#         transaction_date = doc.transaction_date
#         if(doc.workflow_state=='Draft'):
#             if required_by_date < transaction_date:
#                  required_dates.append(item.item_group)

#     if zero_qty_items:
#         zero_qty_items_str = ', '.join(zero_qty_items)
#         frappe.throw("Quantity must be greater than zero for items {0}".format(zero_qty_items_str))

#     if required_dates:
#         required_date_items_str = ', '.join(required_dates)
#         frappe.throw("Required date must be greater than or equal to Today for items {0}".format(required_date_items_str))



# It's is working properly

# import frappe
# from datetime import date, datetime
# from dateutil import parser

# @frappe.whitelist()
# def validate_asset_request_item(doc, method):
#     zero_qty_items = []
#     required_dates = []

#     for item in doc.items:
#         if item.required_qty <= 0:
#             zero_qty_items.append(item.item_group)

#         required_by_date = item.required_by_date
#         transaction_date = doc.transaction_date

#         if doc.workflow_state == 'Draft':
#             # Convert the required_by_date string to datetime object
#             required_by_date = parser.parse(required_by_date)
#             # Convert the transaction_date string to datetime object
#             transaction_date = parser.parse(transaction_date)

#             if required_by_date < transaction_date:
#                 required_dates.append(f'<strong>{item.item_group}</strong>')  # Wrap item_group in <strong> HTML tag

#     if zero_qty_items:
#         zero_qty_items_str = ', '.join(zero_qty_items)
#         frappe.throw("Quantity must be greater than zero for items {0}".format(zero_qty_items_str))

#     if required_dates:
#         required_date_items_str = ', '.join(required_dates)
#         frappe.throw("Required date must be greater than or equal to Today for items: {0}".format(required_date_items_str), title="Validation Error")











# It's  working properly

# import frappe
# from datetime import date, datetime
# from dateutil import parser

# @frappe.whitelist()
# def validate_asset_request_item(doc, method):
#     zero_qty_items = []
#     required_dates = []
#     unique_items = set()  # To store unique item values

#     for idx, item in enumerate(doc.items, start=1):
#         if item.required_qty <= 0:
#             zero_qty_items.append(f"<strong>Row {idx}: {item.item_group}</strong>")

#         required_by_date = item.required_by_date
#         transaction_date = doc.transaction_date

#         if doc.workflow_state == 'Draft':
#             # Convert the required_by_date string to datetime object
#             required_by_date = parser.parse(required_by_date)
#             # Convert the transaction_date string to datetime object
#             transaction_date = parser.parse(transaction_date)

#             if required_by_date < transaction_date:
#                 required_dates.append(f"<strong>Row {idx}: {item.item_group}</strong>")

#         # Check for duplicate item values
#         if item.item_group in unique_items:
#             frappe.throw(f"Duplicate item found in Row {idx}: {item.item_group}", title="Validation Error")
#         else:
#             unique_items.add(item.item_group)

#     error_messages = []

#     if zero_qty_items:
#         error_messages.append("Quantity must be greater than zero for items:")
#         error_messages.extend(zero_qty_items)

#     if required_dates:
#         error_messages.append("Required date must be greater than or equal to Today for items:")
#         error_messages.extend(required_dates)

#     if error_messages:
#         error_message = "<br>".join(error_messages)
#         frappe.throw(error_message, title="Validation Error")










# # It's is working properly

# import frappe
# from dateutil import parser

# @frappe.whitelist()
# def validate_asset_request_item(doc, method):
#     error_messages = []

#     unique_items = set()
#     for idx, item in enumerate(doc.items, start=1):
#         required_by_date = parser.parse(item.required_by_date)
#         transaction_date = parser.parse(doc.transaction_date)

#         if item.required_qty <= 0:
#             error_messages.append(f"Quantity must be greater than zero for items: <strong>Row {idx}: {item.item_group}</strong>")

#         if doc.workflow_state == 'Draft' and required_by_date < transaction_date:
#             error_messages.append(f"Required date must be greater than or equal to Today for items: <strong>Row {idx}: {item.item_group}</strong>")

#         if item.item_group in unique_items:
#             error_messages.append(f"Duplicate item found in <strong>Row {idx}: {item.item_group}</strong>")
#         else:
#             unique_items.add(item.item_group)

#     if error_messages:
#         frappe.throw("<br>".join(error_messages), title="Validation Error")















# # This code is working Properly while importing for subbmit documents (Asset Request)

import frappe
from datetime import date, datetime
from dateutil import parser

@frappe.whitelist()
def validate_asset_request_item(doc, method):
    zero_qty_items = []
    required_dates = []
    unique_items = set()  # To store unique item values

    for idx, item in enumerate(doc.items, start=1):
        if item.required_qty <= 0:
            zero_qty_items.append(f"<strong>Row {idx}: {item.item_group}</strong>")

        required_by_date = item.required_by_date
        transaction_date = doc.transaction_date

        if doc.workflow_state == 'Draft':
            # Ensure that required_by_date and transaction_date are in string format
            required_by_date = str(required_by_date)
            transaction_date = str(transaction_date)

            # Convert the required_by_date string to datetime object
            required_by_date = parser.parse(required_by_date)
            # Convert the transaction_date string to datetime object
            transaction_date = parser.parse(transaction_date)

            if required_by_date < transaction_date:
                required_dates.append(f"<strong>Row {idx}: {item.item_group}</strong>")

        # Check for duplicate item values
        if item.item_group in unique_items:
            frappe.throw(f"Duplicate item found in Row {idx}: {item.item_group}", title="Validation Error")
        else:
            unique_items.add(item.item_group)

    error_messages = []

    if zero_qty_items:
        error_messages.append("Quantity must be greater than zero for items:")
        error_messages.extend(zero_qty_items)

    if required_dates:
        error_messages.append("Required date must be greater than or equal to Today for items:")
        error_messages.extend(required_dates)

    if error_messages:
        error_message = "<br>".join(error_messages)
        frappe.throw(error_message, title="Validation Error")
