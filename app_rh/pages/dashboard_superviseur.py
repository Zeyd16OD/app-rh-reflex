"""
Dashboard Superviseur (placeholder)
"""
import reflex as rx
from ..state import AuthState


def dashboard_superviseur_page() -> rx.Component:
    """Dashboard pour les superviseurs"""
    return rx.center(
        rx.vstack(
            rx.heading("👨‍💼 Dashboard Superviseur", size="9"),
            rx.text(f"Bienvenue, {AuthState.user_email}!", font_size="1.2em"),
            rx.text("Cette page est en cours de développement.", color="#666"),
            rx.button(
                "Déconnexion",
                on_click=AuthState.logout,
                margin_top="2em",
                cursor="pointer",
            ),
            spacing="5",
            align="center",
        ),
        min_height="100vh",
        background="linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)",
    )
