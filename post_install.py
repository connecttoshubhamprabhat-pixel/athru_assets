# /apps/bench/frappe/apps/athru_assets/athru_assets/post_install_script.py

from __future__ import unicode_literals
import frappe

def after_install():
    print("\033[92mThank you for installing Athru Assets app!\033[0m")
