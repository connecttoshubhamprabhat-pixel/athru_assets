from __future__ import unicode_literals
import frappe
from frappe import _
from frappe.utils import cint
from frappe.permissions import has_permission

""" def asset_request_list(doc,user=None):
        if not user:
            user = frappe.session.user
        roles = frappe.get_roles(user)
        itadmins=["Engineer IT","Manager IT", "Asset Manager"]
        if user != 'Administrator' and not any(role in itadmins for role in roles):
            if any(role in ['Employee', 'Employee Manager','Manager'] for role in roles):
                emp_id = frappe.db.get_value('Employee', {'user_id': user})
                users = frappe.db.get_list('Employee', filters={'reports_to': emp_id}, fields=['user_id'], pluck='user_id')
                if users:
                    return "(`tabAsset Request`.owner = {user} or `tabAsset Request`.owner in ({users}))".format(user=frappe.db.escape(user), users=",".join(('"{}"'.format(c) for c in users)))

                return "(`tabAsset Request`.owner = {user})".format(user=frappe.db.escape(user))
        else:
                return "(`tabAsset Request`.status != 'Draft')" """

def asset_request_list(doc,user=None):
        if not user:
            user = frappe.session.user
        roles = frappe.get_roles(user)
        itadmins=["Engineer IT","Manager IT", "Asset Manager"]
        if user != 'Administrator' and not any(role in itadmins for role in roles):
            if any(role in ['Employee', 'ERP_Employees', 'Employee Manager','Manager'] for role in roles):

                emp_id = frappe.db.get_value('Employee', {'user_id': user})

                users = frappe.db.get_list('Employee', filters={'reports_to': emp_id}, fields=['name'], pluck='name')
                if users:
                    return "(`tabAsset Request`.employee = {emp_id} or `tabAsset Request`.employee in ({users}))".format(emp_id=frappe.db.escape(emp_id), users=",".join(('"{}"'.format(c) for c in users)))

                return "(`tabAsset Request`.employee = {emp_id})".format(emp_id=frappe.db.escape(emp_id))
        else:
                return "(`tabAsset Request`.status != 'Draft' or `tabAsset Request`.owner = {user})".format(user=frappe.db.escape(user))
        
        return "(`tabAsset Request`.status != 'Saved')"
        #Use below line of code if you want Engineer IT and above role not to look at the asset requests pending for approval by Manager
        #return "(`tabAsset Request`.status != 'Saved' and `tabAsset Request`.status != 'Approval Pending by Manager' )"



def check_has_permission(doc, user=None, permission_type=None):
    if not user:
        user = frappe.session.user
    roles = frappe.get_roles(user)

    if user == 'Administrator' or 'Employee' not in roles or 'ERP_Employees' not in roles or 'Employee Manager' not in roles:
    # if user == 'Administrator' or 'Employee' not in roles or 'ERP_Employees' not in roles:
        return True

    if  doc.owner != user:
        emp_id = frappe.db.get_value('Employee', {'user_id': user})
        users = frappe.db.get_list('Employee', filters={'reports_to': emp_id}, fields=['user_id'], pluck='user_id', ignore_permissions=True)
        if doc.owner not in users:
            return False    


def asset_movement_list(doc, user=None):
    if not user:
        user = frappe.session.user
    roles = frappe.get_roles(user)

    if user != 'Administrator':
        if any(role in ['Engineer IT'] for role in roles):
            emp_id = frappe.db.get_value('Employee', {'user_id': user})
            users = frappe.db.get_list('Employee', fields=['user_id'], pluck='user_id')
            if users:
                return "(`tabAsset Movement`.owner = {user} or `tabAsset Movement`.owner in ({users}))".format(user=frappe.db.escape(user), users=",".join(('"{}"'.format(c) for c in users)))

            return "(`tabAsset Movement`.owner = {user})".format(user=frappe.db.escape(user))



def check_has_asset_movement_permission(doc, user=None, permission_type=None):
    if not user:
        user = frappe.session.user
    roles = frappe.get_roles(user)

    if user == 'Administrator' or 'Engineet IT' not in roles:
        return True

    if doc.owner != user:
        emp_id = frappe.db.get_value('Employee', {'user_id': user})
        users = frappe.db.get_list('Employee', fields=['user_id'], pluck='user_id', ignore_permissions=True)
        if doc.owner not in users:
            return False

    return True

def asset_list(doc, user=None):
    if not user:
        user = frappe.session.user
    roles = frappe.get_roles(user)
    itadmins=["Engineer IT","Manager IT", "Asset Manager"]
    if user != 'Administrator' and not any(role in itadmins for role in roles):
        emp_id = frappe.db.get_value('Employee', {'user_id': user})
        #users = frappe.db.get_list('Employee', fields=['user_id'], pluck='user_id')
        if emp_id:
            return "(`tabAsset`.owner = {user} or `tabAsset`.custodian in ({empid}))".format(user=frappe.db.escape(user), empid=frappe.db.escape(emp_id))

    else:
            return "(`tabAsset`.status != 'Draft' or `tabAsset`.owner = {user})".format(user=frappe.db.escape(user))











# # # your_custom_app/your_custom_module/doctype/todo/todo.py
# # # # # # # # from __future__ import unicode_literals
# import frappe

# def custom_todo_permission_query_conditions(user):
#     if frappe.session.user == "tharak@starmarkit.com":
#         return ""

#     # Return a condition to restrict the documents based on your requirements
#     return "(`tabToDo`.owner = {user})".format(user=frappe.db.escape(user))

# def custom_todo_has_permission(doc, ptype, user):
#     if frappe.session.user == "tharak@starmarkit.com":
#         return True

#     # Implement additional checks based on your requirements
#     return doc.owner == user
    



    # your_custom_app/your_custom_module/doctype/todo/todo.py
# from __future__ import unicode_literals
import frappe

def custom_todo_permission_query_conditions(user):
    if frappe.session.user == "Administrator":
        return ""
    
    if frappe.session.user == "tharak@starmarkit.com":
        return "(`tabToDo`.color IS NULL OR `tabToDo`.color = '')"

    # Return a condition to restrict the documents based on your requirements
    return "(`tabToDo`.owner = {user})".format(user=frappe.db.escape(user))

def custom_todo_has_permission(doc, ptype, user):
    if frappe.session.user == "Administrator":
        # Administrators can see all ToDo documents
        return True
    
    if frappe.session.user == "tharak@starmarkit.com":
        # Check if color field is empty
        return not doc.get('color')

    # Implement additional checks based on your requirements
    return doc.owner == user
