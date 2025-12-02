"""
Page de vérification OTP
"""
import reflex as rx
from ..state import OTPState


def otp_page() -> rx.Component:
    """Page de saisie du code OTP"""
    return rx.center(
        rx.vstack(
            # Header
            rx.heading(
                "📧 Vérification OTP",
                size="9",
                background_image="linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                background_clip="text",
                font_weight="bold",
                margin_bottom="0.5em",
            ),
            rx.text(
                f"Un code à 6 chiffres a été envoyé à {OTPState.user_email}",
                color="#666",
                font_size="1.1em",
                margin_bottom="2em",
                text_align="center",
            ),
            
            # Formulaire OTP
            rx.card(
                rx.vstack(
                    # Code OTP
                    rx.text("Code OTP", font_weight="500", margin_bottom="0.5em"),
                    rx.input(
                        placeholder="123456",
                        type="text",
                        value=OTPState.otp_code,
                        on_change=OTPState.set_otp_code,
                        max_length=6,
                        size="3",
                        width="100%",
                        text_align="center",
                        font_size="1.5em",
                        letter_spacing="0.3em",
                    ),
                    
                    # Message d'erreur ou succès
                    rx.cond(
                        OTPState.error_message != "",
                        rx.callout(
                            OTPState.error_message,
                            color_scheme=rx.cond(
                                OTPState.error_message.contains("envoyé"),
                                "green",
                                "red",
                            ),
                            margin_top="1em",
                        ),
                    ),
                    
                    # Bouton de vérification
                    rx.button(
                        rx.cond(
                            OTPState.is_loading,
                            rx.hstack(
                                rx.spinner(size="3"),
                                rx.text("Vérification..."),
                                spacing="2",
                            ),
                            rx.text("Valider le code"),
                        ),
                        on_click=OTPState.handle_verify_otp,
                        size="3",
                        width="100%",
                        margin_top="1.5em",
                        cursor="pointer",
                    ),
                    
                    # Bouton renvoyer OTP
                    rx.button(
                        "Renvoyer le code",
                        on_click=OTPState.resend_otp,
                        variant="ghost",
                        size="2",
                        width="100%",
                        margin_top="0.5em",
                        cursor="pointer",
                    ),
                    
                    # Info
                    rx.text(
                        "Le code expire après 5 minutes",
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
            
            # Retour à la connexion
            rx.link(
                rx.button(
                    "← Retour à la connexion",
                    variant="ghost",
                    size="2",
                    margin_top="1em",
                ),
                href="/",
            ),
            
            spacing="0",
            align="center",
        ),
        width="100%",
        min_height="100vh",
        background="linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)",
        padding="2em",
    )
