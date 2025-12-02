"""
Application RH - Point d'entrée principal
"""
import reflex as rx
from .pages import (
    login_page,
    otp_page,
    dashboard_drh_page,
    dashboard_superviseur_page,
    dashboard_employe_page,
)
from .database import init_database


# Initialiser la base de données au démarrage
init_database()


# Créer l'application
app = rx.App(
    theme=rx.theme(
        appearance="light",
        accent_color="violet",
        radius="large",
    )
)

# Ajouter les routes
app.add_page(login_page, route="/", title="Connexion - App RH")
app.add_page(otp_page, route="/otp", title="Vérification OTP - App RH")
app.add_page(dashboard_drh_page, route="/dashboard-drh", title="Dashboard DRH - App RH")
app.add_page(dashboard_superviseur_page, route="/dashboard-superviseur", title="Dashboard Superviseur - App RH")
app.add_page(dashboard_employe_page, route="/dashboard-employe", title="Dashboard Employé - App RH")
