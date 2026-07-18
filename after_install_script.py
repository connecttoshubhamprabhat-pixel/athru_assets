
from __future__ import unicode_literals
import frappe
from athru_assets.utils import update_user_profiles

def after_install():
    update_user_profiles()
# /apps/bench/frappe/apps/athru_assets/athru_assets/after_install_script.py