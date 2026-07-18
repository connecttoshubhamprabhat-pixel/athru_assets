# # /apps/bench/frappe/apps/athru_assets/athru_assets/pre_install_script.py

from __future__ import unicode_literals
import frappe

def before_install():
    # Check if ERPNext is installed
    if 'erpnext' not in frappe.get_installed_apps():
        # Throw an error if ERPNext is not installed
        frappe.msgprint("Error: ERPNext app is not installed. Please install ERPNext first.")
        frappe.throw("Installation aborted due to missing ERPNext app.")

    # Continue with the rest of your pre-installation logic
    from athru_assets.utils import create_initial_profiles
    create_initial_profiles()