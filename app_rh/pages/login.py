"""
Page de connexion
"""
import reflex as rx
from ..state import LoginState


def login_page() -> rx.Component:
    """Page de connexion avec email et mot de passe"""
    return rx.center(
        rx.vstack(
            # Header
            rx.heading(
                "🔐 Application RH",
                size="9",
                background_image="linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                background_clip="text",
                font_weight="bold",
                margin_bottom="0.5em",
            ),
            rx.text(
                "Connectez-vous à votre compte",
                color="#666",
                font_size="1.1em",
                margin_bottom="2em",
            ),
            
            # Formulaire de connexion
            rx.card(
                rx.vstack(
                    # Email
                    rx.text("Email", font_weight="500", margin_bottom="0.5em"),
                    rx.input(
                        placeholder="votre.email@entreprise.com",
                        type="email",
                        value=LoginState.email,
                        on_change=LoginState.set_email,
                        size="3",
                        width="100%",
                    ),
                    
                    # Mot de passe
                    rx.text("Mot de passe", font_weight="500", margin_bottom="0.5em", margin_top="1em"),
                    rx.input(
                        placeholder="••••••••",
                        type="password",
                        value=LoginState.password,
                        on_change=LoginState.set_password,
                        size="3",
                        width="100%",
                    ),
                    
                    # Message d'erreur
                    rx.cond(
                        LoginState.error_message != "",
                        rx.callout(
                            LoginState.error_message,
                            color_scheme="red",
                            margin_top="1em",
                        ),
                    ),
                    
                    # Bouton de connexion
                    rx.button(
                        rx.cond(
                            LoginState.is_loading,
                            rx.hstack(
                                rx.spinner(size="3"),
                                rx.text("Connexion..."),
                                spacing="2",
                            ),
                            rx.text("Se connecter"),
                        ),
                        on_click=LoginState.handle_login,
                        size="3",
                        width="100%",
                        margin_top="1.5em",
                        cursor="pointer",
                    ),
                    
                    # Info
                    rx.text(
                        "Un code OTP sera envoyé à votre email",
                        color="#999",
                        font_size="0.9em",
                        text_align="center",
                        margin_top="1em",
                    ),
                    
                    spacing="0",
                    width="100%",
                ),
                width="400px",
                padding="2em",
            ),
            
            # Footer
            rx.text(
                "© 2025 Application RH - Sécurisée par OTP",
                color="#999",
                font_size="0.85em",
                margin_top="2em",
            ),
            
            spacing="0",
            align="center",
        ),
        width="100%",
        min_height="100vh",
        background="linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)",
        padding="2em",
    )
