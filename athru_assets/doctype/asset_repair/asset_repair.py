# # /apps/bench/frappe/apps/athru_assets/athru_assets/athru_assets/doctype/asset_repair/asset_repair.py

# # If there's a draft Asset Repair document with "Pending" repair status for the same asset, refrain from creating a new one.
from __future__ import unicode_literals
import frappe
from frappe import _

def validate(doc, method):
    if doc.get('__islocal'):
        # Check if an Asset Repair document with status 'Pending' already exists for the selected asset
        existing_repair = frappe.get_all('Asset Repair',
                                          filters={
                                              'asset': doc.asset,
                                              'repair_status': "Pending"  # Status 'Pending'
                                          },
                                          fields=['name'])

        if existing_repair and len(existing_repair) > 0:
            existing_doc_name = existing_repair[0]['name']
            existing_doc_link = frappe.utils.get_url_to_form("Asset Repair", existing_doc_name)
            frappe.throw(_('Another pending Asset Repair document (<a href="{0}"><strong>{1}</strong></a>) already exists for this asset.<br>'
                           '<ul><li><strong>{2}</strong></li></ul>').format(existing_doc_link, existing_doc_name, doc.asset))
        else:
            # Add a welcome message when a new Asset Repair document is created
            frappe.msgprint(_('Welcome! A new Asset Repair document has been created for asset {0}<br>'
                              '<ul><li><strong>{1}</strong></li></ul>').format(doc.asset, doc.name))

# # Your other code related to Asset Repair can go here
