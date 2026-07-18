import frappe
from frappe import _

@frappe.whitelist()
def get_available_assets():
    assigned_assets = frappe.get_all(
        'Asset',
        filters={
            'custodian': ''
        },
        pluck='name'
    )
    if not assigned_assets:
        return ('No assigned assets found')

    available_assets = frappe.get_all(
        'Asset',
        filters={
            'custodian': '',
            'name': ('not in', assigned_assets)
        },
        fields=['name', 'asset_name']
    )

    if not available_assets:
        return ('No available assets found')

    return available_assets

@frappe.whitelist()
def validate_asset_movement(doc, method):
    # Get list of assets that do not have a custodian
    unassigned_assets = frappe.get_list(
        "Asset",
        filters={
            "custodian": ""
        },
        pluck="name"
    )

    # Get list of assets in Asset Movement Item child table
    moved_assets = []
    for item in doc.assets:
        if item.asset:
            moved_assets.append(item.asset)

    # Check if any moved asset already has a custodian
    for asset in moved_assets:
        custodian = frappe.db.get_value("Asset", asset, "custodian")
        if custodian:
            frappe.throw(_("Asset {0} is already assigned to {1}").format(asset, custodian))

    # Check if any moved asset has already been moved in a previous Asset Movement
    #already_moved_assets = list(set(moved_assets) & set(unassigned_assets))
    already_moved_assets = list(set(moved_assets))
    if already_moved_assets:
        frappe.throw(_("Assets {0} have already been moved").format(", ".join(already_moved_assets)))