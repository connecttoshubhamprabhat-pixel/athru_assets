
# # /apps/bench/frappe/apps/athru_assets/athru_assets/utils.py

# from __future__ import unicode_literals
# import frappe

# def create_initial_profiles():
#     # Check if Module Profile "Employee" exists
#     if not frappe.db.exists("Module Profile", {"name": "Employee"}):
#         # Create Module Profile for "Employee"
#         frappe.get_doc({
#             "doctype": "Module Profile",
#             "module_profile_name": "Employee"
#         }).insert()

#     # Check if Role Profile "Employee" exists
#     role_profile_name = "Employee"
#     role_profile_exists = frappe.db.exists("Role Profile", {"name": role_profile_name})

#     # Create or update Role Profile for "Employee"
#     update_role_profile(role_profile_name, ["HR Manager", "Sales User", "HR User"])

#     # Create or update Module Profile for "Employee"
#     update_module_profile(role_profile_name, ["ATHRU assets", "Accounts", "Assets", "Automation", "Bulk Transaction", "Buying", "CRM", "Communication", "Contacts", "Core", "Custom", "Desk", "ERPNext Integrations", "Email", "Geo", "Integrations", "Maintenance", "Manufacturing", "Payroll", "Portal", "Printing", "Projects", "Quality Management", "Regional", "Selling", "Setup", "Social", "Stock", "Subcontracting", "Support", "Telephony", "Utilities", "Website", "Workflow"])

# def update_role_profile(role_profile_name, roles_to_add):
#     # Check if Role Profile exists
#     if not frappe.db.exists("Role Profile", {"name": role_profile_name}):
#         # Create Role Profile if it doesn't exist
#         frappe.get_doc({
#             "doctype": "Role Profile",
#             "role_profile": role_profile_name
#         }).insert()

#     # Get the Role Profile document
#     role_profile = frappe.get_doc("Role Profile", role_profile_name)

#     # Clear existing roles
#     role_profile.roles = []

#     # Set the roles directly in the "roles" field (linked to "Has Role" doctype)
#     for role_to_add in roles_to_add:
#         role_profile.append("roles", {"role": role_to_add, "doctype": "Has Role"})

#     # Save the changes
#     role_profile.save()

# def update_module_profile(module_profile_name, modules_to_add):
#     # Get the Module Profile document
#     module_profile = frappe.get_doc("Module Profile", module_profile_name)

#     # Unselect all modules
#     module_profile.block_modules = []

#     # Save the changes to unselect modules
#     module_profile.save()

#     # Set the specific modules in the "Block Module" table
#     for module in modules_to_add:
#         module_profile.append("block_modules", {"module": module, "doctype": "Block Module", "enabled": 1})

#     # Save the changes
#     module_profile.save()

# def update_user_profiles():
#     # Update user profiles for all users except "Administrator" and "Guest"
#     users = frappe.get_all("User", filters={"name": ("not in", ["Administrator", "Guest"])}, pluck="name")

#     for user in users:
#         # Update user profile fields
#         frappe.db.set_value("User", user, "role_profile_name", "Employee")
#         frappe.db.set_value("User", user, "module_profile", "Employee")




















































# /apps/bench/frappe/apps/athru_assets/athru_assets/utils.py

from __future__ import unicode_literals
import frappe

def create_initial_profiles():
    # Check if Module Profile "Employee" exists
    if not frappe.db.exists("Module Profile", {"name": "Employee"}):
        # Create Module Profile for "Employee"
        frappe.get_doc({
            "doctype": "Module Profile",
            "module_profile_name": "Employee"
        }).insert()

    # Check if Role Profile "Employee" exists
    role_profile_name = "Employee"
    role_profile_exists = frappe.db.exists("Role Profile", {"name": role_profile_name})

    # Create or update Role Profile for "Employee"
    update_role_profile(role_profile_name, ["HR Manager", "Sales User", "HR User"])

    # Create or update Module Profile for "Employee"
    update_module_profile(role_profile_name, ["ATHRU assets", "Accounts", "Assets", "Automation", "Bulk Transaction", "Buying", "CRM", "Communication", "Contacts", "Core", "Custom", "Desk", "ERPNext Integrations", "Email", "Geo", "Integrations", "Maintenance", "Manufacturing", "Portal", "Printing", "Projects", "Quality Management", "Regional", "Selling", "Setup", "Social", "Stock", "Subcontracting", "Support", "Telephony", "Utilities", "Website", "Workflow"])

    # Save the changes to the user profiles
    update_user_profiles()

def update_role_profile(role_profile_name, roles_to_add):
    # Check if Role Profile exists
    if not frappe.db.exists("Role Profile", {"name": role_profile_name}):
        # Create Role Profile if it doesn't exist
        frappe.get_doc({
            "doctype": "Role Profile",
            "role_profile": role_profile_name
        }).insert()

    # Get the Role Profile document
    role_profile = frappe.get_doc("Role Profile", role_profile_name)

    # Clear existing roles
    role_profile.roles = []

    # Set the roles directly in the "roles" field (linked to "Has Role" doctype)
    for role_to_add in roles_to_add:
        role_profile.append("roles", {"role": role_to_add, "doctype": "Has Role"})

    # Save the changes
    role_profile.save()

def update_module_profile(module_profile_name, modules_to_add):
    # Get the Module Profile document
    module_profile = frappe.get_doc("Module Profile", module_profile_name)

    # Unselect all modules
    module_profile.block_modules = []

    # Save the changes to unselect modules
    module_profile.save()

    # Set the specific modules in the "Block Module" table
    for module in modules_to_add:
        module_profile.append("block_modules", {"module": module, "doctype": "Block Module", "enabled": 1})

    # Save the changes
    module_profile.save()

def update_user_profiles():
    # Update user profiles for all users except "Administrator" and "Guest"
    users = frappe.get_all("User", filters={"name": ("not in", ["Administrator", "Guest"])}, pluck="name")

    for user in users:
        # Update user profile fields
        frappe.db.set_value("User", user, "role_profile_name", "Employee")
        frappe.db.set_value("User", user, "module_profile", "Employee")
        # Save the changes to the user profile
        frappe.get_doc("User", user).save()
