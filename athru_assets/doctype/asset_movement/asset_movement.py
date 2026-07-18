
from __future__ import unicode_literals
import frappe
from frappe.model.mapper import get_mapped_doc

def on_submit(doc, method):
    if doc.transfer_to == 'Desk to Location (Store)':
        for asset in doc.assets:
            # frappe.db.set_value('Asset', asset.asset, 'user_type', '')
            frappe.db.set_value('Asset', asset.asset, {'asset_status': 'In Stock', 'user_type': ''})
        frappe.db.commit()

    if doc.transfer_to == 'Location (Store) to Desk':
        for asset in doc.assets:
            # frappe.db.set_value('Asset', asset.asset, 'asset_status', 'In Stock')
            # frappe.db.set_value('Asset', asset.asset, 'user_type', '')
            frappe.db.set_value('Asset', asset.asset, {'asset_status': 'Allocated', 'user_type': 'Not User'})
        frappe.db.commit()

    if doc.purpose == 'Issue':
        for asset in doc.assets:
            frappe.db.set_value('Asset', asset.asset, 'asset_status', 'Allocated')
            if doc.wfh:
                frappe.db.set_value('Asset', asset.asset, 'location', 'WFH')
            else:
                frappe.db.set_value('Asset', asset.asset, 'location', doc.source_location)
        frappe.db.commit()  

    
    # if doc.purpose == 'Transfer':
    #     for asset in doc.assets:
    #         if asset.target_location in ['BLR- Camelot', 'BLR - Wings', 'MYSORE', 'MYS - RR', 'Bengaluru']:
    #             frappe.db.set_value('Asset', asset.asset, 'asset_status', 'In Stock')
    #         else:
    #             frappe.db.set_value('Asset', asset.asset, 'asset_status', 'Allocated')
    #     frappe.db.commit()
        



    if doc.purpose == 'Transfer':
        for asset in doc.assets:
            if asset.target_location in ['BLR - Wings', 'MYSORE', 'MYS - RR', 'Bengaluru']:
                frappe.db.set_value('Asset', asset.asset, 'asset_status', 'In Stock')
            elif asset.target_location == 'BLR - Camelot' and asset.source_location == 'MYSORE':
                frappe.db.set_value('Asset', asset.asset, 'location', 'MYSORE')
                frappe.db.set_value('Asset', asset.asset, 'asset_status', 'In Stock')
            else:
                frappe.db.set_value('Asset', asset.asset, 'asset_status', 'Allocated')
        frappe.db.commit()
        








    if doc.purpose == 'Receipt':
        for asset in doc.assets:
            if asset.target_location in ['BLR- Camelot', 'BLR - Wings', 'MYSORE', 'MYS - RR', 'Bengaluru'] and asset.to_employee is None:
                frappe.db.set_value('Asset', asset.asset, 'asset_status', 'In Stock')
            else:
                frappe.db.set_value('Asset', asset.asset, 'asset_status', 'Allocated')
        frappe.db.commit()





# def on_cancel(doc, method):
#     if doc.purpose == 'Issue':
#         for asset in doc.assets:
#             frappe.db.set_value('Asset', asset.asset, 'asset_status', 'In Stock')
#             frappe.db.set_value('Asset', asset.asset, 'custodian_name', '')
#             frappe.db.set_value('Asset', asset.asset, 'location', doc.source_location)
#             frappe.db.set_value('Asset', asset.asset, 'user_type', '')
#         frappe.db.commit()

















# Validate asset in table, throw error message if duplicate asset found, JS is also written, it will work when JS fail

from frappe import _

def check_for_duplicate_assets(doc, method):
    assets = set()

    for asset in doc.assets:
        if asset.asset in assets:
            frappe.throw(_("Asset {0} appears more than once in the Assets table.".format(asset.asset)))

        assets.add(asset.asset)













# Testing action button using Documents Action in Asset Movement


@frappe.whitelist()
def test_hello():
    print(frappe.frm_dict)
    frappe.msgprint(_("Test Hello"))
















# # # # Set location field value of asset to MYSORE if asset is transferring from "MYSORE" to "BLR - Camelot"
# import frappe

# def update_assets_location(doc, method):
#     for a in doc.assets:
#         asset = frappe.get_doc("Asset", a.asset)

#         # Additional condition for Transfer
#         if doc.purpose == "Transfer" and doc.transfer_to == "Location to Location":
#             # Add debug messages to identify the issue
#             frappe.msgprint(f"Transfer condition met for Asset {a.asset}. Source: {a.source_location}, Target: {a.target_location}", alert=True)

#             # Check if the condition is met
#             if a.source_location == "MYSORE" and a.target_location == "BLR - Camelot":
#                 frappe.db.set_value("Asset", a.asset, "location", "MYSORE")
#                 msg = f"Location updated to 'MYSORE' for Asset {a.asset} due to Transfer."
#                 frappe.msgprint(msg, alert=True)
#             else:
#                 frappe.msgprint(f"Condition not met for Asset {a.asset}. Source: {a.source_location}, Target: {a.target_location}", alert=True)














# athru_assets/athru_assets/doctype/asset_movement/asset_movement.py
import frappe

@frappe.whitelist()
def get_total_asset_movements():
    total_movements = frappe.db.count('Asset Movement')
    return total_movements




# athru_assets/athru_assets/doctype/asset_movement/asset_movement.py
@frappe.whitelist()
def get_total_asset_movements_by_purpose(purpose):
    if purpose == 'All':
        total_movements = frappe.db.count('Asset Movement')
    else:
        total_movements = frappe.db.count('Asset Movement', filters={'purpose': purpose})

    # Convert count to string and return
    return str(total_movements)


