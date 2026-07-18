from __future__ import unicode_literals
from . import __version__ as app_version
import frappe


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



app_include_css = [
    # "/assets/athru_assets/theme/assets/vendor/bootstrap/css/bootstrap.min.css",
    # "/assets/athru_assets/theme/assets/vendor/bootstrap-icons/bootstrap-icons.css",
    # "/assets/athru_assets/theme/assets/vendor/aos/aos.css",
    # "/assets/athru_assets/theme/assets/vendor/glightbox/css/glightbox.min.css",
    # "/assets/athru_assets/theme/assets/vendor/swiper/swiper-bundle.min.css",
    "/assets/athru_assets/css/custom___test_hide.css",
    "/assets/athru_assets/theme/assets/css/login_nav_bar_hide.css",
]


doctype_js = {
    "Asset Movement": "public/js/asset_movement.js",
    "Employee": "public/js/employee.js",
    "Asset Request": "public/js/asset_request.js",
    "Asset": "public/js/asset.js",
    "Asset Repair": "public/js/asset_repair.js",
}

permission_query_conditions = {
    "Asset Request": "athru_assets.permission_condition.asset_request_list",
    "Asset": "athru_assets.permission_condition.asset_list",
    # "ToDo": "athru_assets.permission_condition.custom_todo_permission_query_conditions",
}

has_permission = {
    "Asset Request": "athru_assets.permission_condition.check_has_permission",
    # "ToDo": "athru_assets.permission_condition.custom_todo_has_permission",
}

doc_events = {
    "Asset Request": {
        "on_update": "athru_assets.athru_assets.doctype.asset_request.asset_request.send_notification_to_manager",
        "validate": "athru_assets.athru_assets.validations.asset_request_validations.validate_asset_request_item"
    },
    "Asset Movement": {
        "on_submit": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_submit",
        "on_cancel": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_cancel",
        "after_insert": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.get_filtered_asset_movements"
    },
}

doc_events.update({
    "Asset Request": {
        "on_submit": "athru_assets.athru_assets.doctype.asset_request.asset_request.send_whatsapp_message",
    },
    "Asset Movement": {
        "validate": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.check_for_duplicate_assets"
    },
    "Asset Request": {
        "validate": "athru_assets.athru_assets.doctype.asset_request.asset_request.check_for_duplicate_assets"
    },
    "Asset Movement": {
        "on_submit": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.on_submit"
    },
    "Asset Repair": {
        "validate": "athru_assets.athru_assets.doctype.asset_repair.asset_repair.validate"
    },
})

# Other configurations and hooks can be added here





# In your hooks.py file

# Expose the method to the client-side
# Whitelisted methods Show total Asset Movement count againt the same asset movement button with Delete Asset Movement button
methods = [
    "athru_assets.athru_assets.doctype.asset_request.asset_request.get_total_asset_movements",
]





# doc_events = {
#     "Asset Movement": {
#         "on_submit": "athru_assets.athru_assets.doctype.asset_movement.asset_movement.update_assets_location"
#     }
# }





before_install = "athru_assets.pre_install_script.before_install"
after_install = "athru_assets.after_install_script.after_install"






doc_events = {
    "Journal Entry": {
        "before_submit": "athru_assets.athru_assets.doctype.journal_entry.journal_entry.before_submit",
        "before_cancel": "athru_assets.athru_assets.doctype.journal_entry.journal_entry.before_cancel",
        "onload": "athru_assets.athru_assets.doctype.journal_entry.journal_entry.onload"
    }
}


# # # not working below hooks
# app_include_js = "/assets/athru_assets/public/js/asset_movement_list.js"


fixtures = [
    # export all records from the Web Page table
    "Web Page",
    "Print Format",
    "Letter Head",
    "Client Script"
]