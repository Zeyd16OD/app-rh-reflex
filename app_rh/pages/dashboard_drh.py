"""
Dashboard DRH - Gestion des utilisateurs
"""
import reflex as rx
from ..state import DRHState


def user_row(user: dict) -> rx.Component:
    """Composant pour une ligne du tableau utilisateur"""
    return rx.table.row(
        rx.table.cell(user["email"]),
        rx.table.cell(
            rx.badge(
                user["role"],
                color_scheme=rx.cond(
                    user["role"] == "DRH",
                    "blue",
                    rx.cond(
                        user["role"] == "Superviseur",
                        "green",
                        "gray",
                    ),
                ),
            )
        ),
        rx.table.cell(user["created_at"]),
        rx.table.cell(
            rx.hstack(
                rx.button(
                    "🗑️",
                    on_click=lambda: DRHState.delete_user_by_id(user["id"]),
                    size="1",
                    color_scheme="red",
                    variant="soft",
                    cursor="pointer",
                ),
                spacing="2",
            )
        ),
    )


def dashboard_drh_page() -> rx.Component:
    """Dashboard pour les DRH"""
    return rx.box(
        # Header
        rx.box(
            rx.hstack(
                rx.heading(
                    "👔 Dashboard DRH",
                    size="8",
                    color="white",
                ),
                rx.spacer(),
                rx.hstack(
                    rx.text(
                        f"Connecté: {DRHState.user_email}",
                        color="white",
                    ),
                    rx.button(
                        "Déconnexion",
                        on_click=DRHState.logout,
                        variant="soft",
                        cursor="pointer",
                    ),
                    spacing="3",
                ),
                width="100%",
                align="center",
            ),
            background="linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            padding="2em",
            margin_bottom="2em",
        ),
        
        # Contenu principal
        rx.container(
            rx.vstack(
                # Messages
                rx.cond(
                    DRHState.error_message != "",
                    rx.callout(
                        DRHState.error_message,
                        color_scheme="red",
                        margin_bottom="1em",
                    ),
                ),
                rx.cond(
                    DRHState.success_message != "",
                    rx.callout(
                        DRHState.success_message,
                        color_scheme="green",
                        margin_bottom="1em",
                    ),
                ),
                
                # Formulaire de création d'utilisateur
                rx.card(
                    rx.vstack(
                        rx.heading("➕ Créer un nouveau compte", size="6", margin_bottom="1em"),
                        
                        rx.hstack(
                            rx.vstack(
                                rx.text("Email", font_weight="500", font_size="0.9em"),
                                rx.input(
                                    placeholder="email@entreprise.com",
                                    value=DRHState.form_email,
                                    on_change=DRHState.set_form_email,
                                    size="3",
                                    width="100%",
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            rx.vstack(
                                rx.text("Mot de passe", font_weight="500", font_size="0.9em"),
                                rx.input(
                                    placeholder="Minimum 6 caractères",
                                    type="password",
                                    value=DRHState.form_password,
                                    on_change=DRHState.set_form_password,
                                    size="3",
                                    width="100%",
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            rx.vstack(
                                rx.text("Rôle", font_weight="500", font_size="0.9em"),
                                rx.select(
                                    ["Employe", "Superviseur", "DRH"],
                                    value=DRHState.form_role,
                                    on_change=DRHState.set_form_role,
                                    size="3",
                                ),
                                spacing="1",
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        
                        rx.button(
                            rx.cond(
                                DRHState.is_loading,
                                rx.hstack(
                                    rx.spinner(size="3"),
                                    rx.text("Création..."),
                                    spacing="2",
                                ),
                                rx.text("Créer le compte"),
                            ),
                            on_click=DRHState.create_new_user,
                            size="3",
                            margin_top="1em",
                            cursor="pointer",
                        ),
                        
                        spacing="3",
                        width="100%",
                    ),
                    margin_bottom="2em",
                ),
                
                # Tableau des utilisateurs
                rx.card(
                    rx.vstack(
                        rx.heading("👥 Liste des utilisateurs", size="6", margin_bottom="1em"),
                        
                        rx.table.root(
                            rx.table.header(
                                rx.table.row(
                                    rx.table.column_header_cell("Email"),
                                    rx.table.column_header_cell("Rôle"),
                                    rx.table.column_header_cell("Date de création"),
                                    rx.table.column_header_cell("Actions"),
                                ),
                            ),
                            rx.table.body(
                                rx.foreach(
                                    DRHState.users,
                                    user_row,
                                ),
                            ),
                            width="100%",
                            variant="surface",
                        ),
                        
                        spacing="3",
                        width="100%",
                    ),
                ),
                
                spacing="3",
                width="100%",
            ),
            max_width="1200px",
            padding="2em",
        ),
        
        min_height="100vh",
        background="#f5f7fa",
        on_mount=DRHState.on_mount,
    )
