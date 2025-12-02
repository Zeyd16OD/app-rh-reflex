"""
Package des pages
"""
from .login import login_page
from .otp import otp_page
from .dashboard_drh import dashboard_drh_page
from .dashboard_superviseur import dashboard_superviseur_page
from .dashboard_employe import dashboard_employe_page

__all__ = [
    "login_page",
    "otp_page",
    "dashboard_drh_page",
    "dashboard_superviseur_page",
    "dashboard_employe_page",
]
