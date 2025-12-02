"""
Modèles de base de données pour l'application RH
"""
from datetime import datetime
from typing import Optional
import reflex as rx


class User(rx.Model, table=True):
    """Modèle utilisateur avec email, mot de passe haché et rôle"""
    email: str
    password_hash: str
    role: str  # "DRH" | "Superviseur" | "Employe"
    created_at: datetime = datetime.now()


class OTP(rx.Model, table=True):
    """Modèle pour les codes OTP à usage unique"""
    user_id: int
    code: str
    expires_at: datetime
    is_used: bool = False
    created_at: datetime = datetime.now()
