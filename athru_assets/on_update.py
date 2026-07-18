from frappe.utils import cstr

def on_update(doc, event):
    if doc.employee:
        employee = frappe.get_doc("Employee", doc.employee)
        if employee.reports_to:
            manager = frappe.get_doc("Employee", employee.reports_to)
            full_name_parts = []
            if manager.first_name:
                full_name_parts.append(manager.first_name)
            if manager.middle_name:
                full_name_parts.append(manager.middle_name)
            if manager.last_name:
                full_name_parts.append(manager.last_name)
            doc.reports_to_full_name = ' '.join(full_name_parts)
        else:
            doc.reports_to_full_name = ""
        doc.save() 
