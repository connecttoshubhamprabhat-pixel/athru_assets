import frappe
from frappe import _
from frappe.workflow.doctype.workflow.workflow import Workflow
from frappe.workflow.doctype.workflow_action.workflow_action import WorkflowAction

@frappe.whitelist()
def trigger_workflow(docname):
    """Trigger the Asset Request Workflow manually"""
    doc = frappe.get_doc("Asset Request", docname)
    workflow = AssetRequestWorkflow(doc)
    workflow.apply_workflow()
    
def get_workflow():
    return {
        "docstatus": 0,
        "states": [
            {
                "state": "Pending for Manager Approval",
                "allowed": ["Employee"],
                "next_state": "Approved",
                "action": "athru_assets.athru_assets.doctype.asset_request.asset_request_workflow.manager_approval",
                "doc_status": 1,
                "color": "#d6eaf8"
            },
            {
                "state": "Approved",
                "allowed": ["Employee"],
                "doc_status": 1,
                "color": "#d4efdf"
            }
        ],
        "transitions": [
            {
                "state": "Pending for Manager Approval",
                "action": "Approve",
                "next_state": "Pending for Engineer IT Approval",
                "allowed": ["Employee Manager"],
                "condition": "doc.reports_to==frappe.session.user"
            }
        ],
        "workflow_state_field": "workflow_state",
        "workflow_state_changed": "athru_assets.athru_assets.doctype.asset_request.asset_request_workflow.workflow_state_changed"
    }
def send_email_to_manager(doc, state):
    subject = _("Asset Request {0} Pending for your Approval").format(doc.name)
    message = _("""Dear {0},<br><br>Asset Request {1} has been submitted and is pending for your approval.<br><br>Thank you.<br>{2}""").format(doc.manager_name, doc.name, frappe.utils.get_url())
    frappe.sendmail(
        recipients=[doc.reports_to],
        subject=subject,
        message=message
    )

def on_update(self):
    if self.workflow_state == "Draft" and self.docstatus == 0:
        self.workflow_state = "Pending for Manager Approval"
        self.add_comment("Workflow", _("Pending for Manager Approval"))
        self.save()
        send_email_to_manager(self, "Pending for Manager Approval")

def manager_approval(workflow_name, doc_name):
    doc = frappe.get_doc("Asset Request", doc_name)
    doc.workflow_state = "Approved"
    doc.save(ignore_permissions=True)
    frappe.msgprint(_("Asset Request {0} has been approved").format(doc.name))

# def workflow_state_changed(doc, action):
#     if doc.workflow_state == "Pending for Manager Approval":
#         create_workflow_action('Approve', doc.doctype, doc.name)

def send_email(recipients, subject, message):
    frappe.sendmail(
        recipients=recipients,
        subject=subject,
        message=message
    )

def workflow_state_changed(doc, action):
    if doc.workflow_state == "Pending for Manager Approval":
        workflow_action = WorkflowAction(
            action='Approve',
            status='Open',
            reference_doctype=doc.doctype,
            reference_name=doc.name,
            user=frappe.session.user
        )
        workflow_action.insert(ignore_permissions=True)

class AssetRequestWorkflow(Workflow):
        if self.doc.workflow_state == "Pending for Manager Approval":
            # find the employee manager
            employee = frappe.get_doc("Employee", self.doc.raised_by)
            employee_manager = employee.reports_to
            if not employee_manager:
                frappe.throw(_("Cannot find Employee Manager for {0}").format(employee.employee_name))

            # set the next workflow state and assign to employee manager
            self.doc.workflow_state = "Pending for Engineer IT Approval"
            self.doc.pending_to = employee_manager
            self.doc.add_comment("Workflow", _("Pending for Engineer IT Approval"))
            self.doc.save()

            # send email to employee manager
            subject = _("Asset Request {0} pending for your approval").format(self.doc.name)
            message = _("Please approve the Asset Request {0}").format(self.doc.name)
            send_email([employee_manager], subject, message)

        elif self.doc.workflow_state == "Pending for Engineer IT Approval":
            # find the engineer IT users
            users = frappe.get_list("User", filters={"role": "Engineer IT"})
            if not users:
                frappe.throw(_("Cannot find Engineer IT users"))

            # set the next workflow state and assign to Engineer IT users
            self.doc.workflow_state = "Approved"
            self.doc.pending_to = None
            self.doc.add_comment("Workflow", _("Approved"))
           
