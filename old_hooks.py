from __future__ import unicode_literals
from . import __version__ as app_version

app_name = "athru_assets"
app_title = "ATHRU Assets"
app_publisher = "ATHRU Technologies Pvt Ltd"
app_description = "All customizations required for general purpose are added here"
app_email = "shivanandb@athrutec.com"
app_license = "MIT"

website_context = {
    "favicon": "/assets/athru_assets/image/logo.jpg",
    "banner_image": "/assets/athru_assets/image/Starmark_Logo1.png",
    "splash_image": "/assets/athru_assets/image/Starmark_Logo1.png",
    "app-logo": "/assets/athru_assets/image/logo.jpg",
}

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/athru_assets/css/athru_assets.css"
# app_include_js = "/assets/athru_assets/js/athru_assets.js"

# app_include_js = "/assets/athru_assets/doctype/js/athru_assets.js"

# include js, css files in header of web template
# web_include_css = "/assets/athru_assets/css/athru_assets.css"
# web_include_js = "/assets/athru_assets/js/athru_assets.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "athru_assets/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

doctype_js = {
    "Asset Movement": "public/js/asset_movement.js",
    "Employee": "public/js/employee.js",
    "Asset Request": "public/js/asset_request.js",
    "Asset": "public/js/asset.js",
    "Asset Repair": "public/js/asset_repair.js",
}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "athru_assets.utils.jinja_methods",
# 	"filters": "athru_assets.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "athru_assets.install.before_install"
# after_install = "athru_assets.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "athru_assets.uninstall.before_uninstall"
# after_uninstall = "athru_assets.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "athru_assets.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }

permission_query_conditions = {
    "Asset Request": "athru_assets.permission_condition.asset_request_list",
    "Asset": "athru_assets.permission_condition.asset_list",
    # "Asset Movement": "athru_assets.permission_condition.asset_movement_list"
}

#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

has_permission = {
    "Asset Request": "athru_assets.permission_condition.check_has_permission",
    # "Asset Movement": "athru_assets.permission_condition.check_has_asset_movement_permission"
}


# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "athru_assets.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# doc_events = {
#     "Asset Request": {
#         "on_update": "athru_assets.athru_assets.doctype.asset_request.asset_request_workflow.trigger_workflow",
#         "on_update": "athru_assets.athru_assets.doctype.asset_request.asset_request_workflow.AssetRequestWorkflow"
#     }
# }


doc_events = {
    "Asset Request": {
        # "on_submit": "athru_assets.athru_assets.doctype.asset_request.asset_request.set_asset_request_owner",
        "on_update": "athru_assets.athru_assets.doctype.asset_request.asset_request.send_notification_to_manager",
        "validate": "athru_assets.athru_assets.validations.asset_request_validations.validate_asset_request_item"
        # "on_update": "athru_assets.athru_assets.doctype.asset_request.asset_request.asset_request_on_update"
    },
    "Asset Movement": {
        "on_submit": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_submit"
        # "validate": "athru_assets.athru_assets.validations.asset_movement_validations.validate_asset_movement"
    },
}


# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"athru_assets.tasks.all"
# 	],
# 	"daily": [
# 		"athru_assets.tasks.daily"
# 	],
# 	"hourly": [
# 		"athru_assets.tasks.hourly"
# 	],
# 	"weekly": [
# 		"athru_assets.tasks.weekly"
# 	],
# 	"monthly": [
# 		"athru_assets.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "athru_assets.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "athru_assets.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "athru_assets.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["athru_assets.utils.before_request"]
# after_request = ["athru_assets.utils.after_request"]

# Job Events
# ----------
# before_job = ["athru_assets.utils.before_job"]
# after_job = ["athru_assets.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"athru_assets.auth.validate"
# ]
# fixtures = [
#     # export all records from the Web Page table
#     "Web Page",
#     "Print Format",
#     "Letter Head",
#     "Roles",
# ]







# /apps/bench/frappe/apps/athru_assets/athru_assets/hooks.py

doc_events = {
    'Asset Request': {
        'on_submit': 'athru_assets.athru_assets.doctype.asset_request.asset_request.send_whatsapp_message',
    },
}





# # include css files in header of web pages
app_include_css = "/assets/athru_assets/css/custom___test_hide.css"









# In your hooks.py file

doc_events = {
    "Asset Movement": {
        "validate": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.check_for_duplicate_assets"
        # "on_submit": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_submit",
        # "on_cancel": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_cancel"
    }
}



# In your hooks.py file

doc_events = {
    "Asset Request": {
        "validate": "athru_assets.athru_assets.doctype.asset_request.asset_request.check_for_duplicate_assets"
    }
}




# /apps/bench/frappe/apps/athru_assets/athru_assets/athru_assets/hooks.py

doc_events = {
    "Asset Movement": {
        "on_submit": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_submit"
    }
}







# /apps/bench/frappe/apps/athru_assets/athru_assets/athru_assets/doctype/asset_repair/hooks.py

# from __future__ import unicode_literals

doc_events = {
    "Asset Repair": {
        "validate": "athru_assets.athru_assets.doctype.asset_repair.asset_repair.validate"
    }
}

# End of the file
