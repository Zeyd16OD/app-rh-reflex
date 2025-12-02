"""
États Reflex pour la gestion de l'application
"""
import reflex as rx
from .database import (
    SessionLocal,
    get_user_by_email,
    verify_password,
    create_otp,
    verify_otp,
    get_all_users,
    create_user,
    update_user,
    delete_user,
)
from .auth import send_otp_email


class AuthState(rx.State):
    """État global d'authentification"""
    user_id: int = 0
    user_email: str = ""
    user_role: str = ""
    is_authenticated: bool = False
    
    def logout(self):
        """Déconnexion de l'utilisateur"""
        self.user_id = 0
        self.user_email = ""
        self.user_role = ""
        self.is_authenticated = False
        return rx.redirect("/")
    
    def check_auth(self):
        """Vérifie si l'utilisateur est authentifié"""
        if not self.is_authenticated:
            return rx.redirect("/")


class LoginState(AuthState):
    """État pour la page de connexion"""
    email: str = ""
    password: str = ""
    error_message: str = ""
    is_loading: bool = False
    
    def set_email(self, value: str):
        self.email = value
        
    def set_password(self, value: str):
        self.password = value
    
    async def handle_login(self):
        """Gère la soumission du formulaire de connexion"""
        self.error_message = ""
        self.is_loading = True
        
        yield
        
        # Validation
        if not self.email or not self.password:
            self.error_message = "Email et mot de passe requis"
            self.is_loading = False
            return
        
        # Vérifier les credentials
        with SessionLocal() as session:
            user = get_user_by_email(self.email, session)
            
            if not user or not verify_password(self.password, user.password_hash):
                self.error_message = "Email ou mot de passe incorrect"
                self.is_loading = False
                return
            
            # Générer et envoyer OTP
            otp_code = create_otp(user.id, session)
            send_otp_email(self.email, otp_code)
            
            # Stocker temporairement l'ID utilisateur pour la vérification OTP
            self.user_id = user.id
            self.user_email = user.email
            self.user_role = user.role
        
        self.is_loading = False
        yield rx.redirect("/otp")


class OTPState(AuthState):
    """État pour la vérification OTP"""
    otp_code: str = ""
    error_message: str = ""
    is_loading: bool = False
    
    def set_otp_code(self, value: str):
        self.otp_code = value
    
    async def handle_verify_otp(self):
        """Vérifie le code OTP"""
        self.error_message = ""
        self.is_loading = True
        
        yield
        
        # Validation
        if not self.otp_code or len(self.otp_code) != 6:
            self.error_message = "Code OTP à 6 chiffres requis"
            self.is_loading = False
            return
        
        # Vérifier OTP
        with SessionLocal() as session:
            is_valid = verify_otp(self.user_id, self.otp_code, session)
            
            if not is_valid:
                self.error_message = "Code OTP invalide ou expiré"
                self.is_loading = False
                return
        
        # Authentification réussie
        self.is_authenticated = True
        self.is_loading = False
        
        # Rediriger selon le rôle
        if self.user_role == "DRH":
            yield rx.redirect("/dashboard-drh")
        elif self.user_role == "Superviseur":
            yield rx.redirect("/dashboard-superviseur")
        else:
            yield rx.redirect("/dashboard-employe")
    
    async def resend_otp(self):
        """Renvoie un nouveau code OTP"""
        with SessionLocal() as session:
            otp_code = create_otp(self.user_id, session)
            send_otp_email(self.user_email, otp_code)
        
        self.error_message = "Nouveau code OTP envoyé !"
        yield


class DRHState(AuthState):
    """État pour le dashboard DRH"""
    users: list[dict] = []
    
    # Formulaire de création/édition
    form_email: str = ""
    form_password: str = ""
    form_role: str = "Employe"
    edit_user_id: int = 0
    
    error_message: str = ""
    success_message: str = ""
    is_loading: bool = False
    
    def on_mount(self):
        """Chargement initial des utilisateurs"""
        self.load_users()
    
    def load_users(self):
        """Charge la liste des utilisateurs"""
        with SessionLocal() as session:
            users = get_all_users(session)
            self.users = [
                {
                    "id": user.id,
                    "email": user.email,
                    "role": user.role,
                    "created_at": user.created_at.strftime("%d/%m/%Y %H:%M")
                }
                for user in users
            ]
    
    def set_form_email(self, value: str):
        self.form_email = value
    
    def set_form_password(self, value: str):
        self.form_password = value
    
    def set_form_role(self, value: str):
        self.form_role = value
    
    async def create_new_user(self):
        """Crée un nouveau utilisateur"""
        self.error_message = ""
        self.success_message = ""
        self.is_loading = True
        
        yield
        
        # Validation
        if not self.form_email or not self.form_password:
            self.error_message = "Email et mot de passe requis"
            self.is_loading = False
            return
        
        if len(self.form_password) < 6:
            self.error_message = "Le mot de passe doit contenir au moins 6 caractères"
            self.is_loading = False
            return
        
        try:
            with SessionLocal() as session:
                # Vérifier si l'email existe déjà
                existing = get_user_by_email(self.form_email, session)
                if existing:
                    self.error_message = "Cet email est déjà utilisé"
                    self.is_loading = False
                    return
                
                # Créer l'utilisateur
                create_user(self.form_email, self.form_password, self.form_role, session)
            
            self.success_message = f"Utilisateur {self.form_email} créé avec succès !"
            
            # Réinitialiser le formulaire
            self.form_email = ""
            self.form_password = ""
            self.form_role = "Employe"
            
            # Recharger la liste
            self.load_users()
            
        except Exception as e:
            self.error_message = f"Erreur: {str(e)}"
        
        self.is_loading = False
        yield
    
    async def delete_user_by_id(self, user_id: int):
        """Supprime un utilisateur"""
        self.error_message = ""
        self.success_message = ""
        
        # Ne pas permettre de supprimer son propre compte
        if user_id == self.user_id:
            self.error_message = "Vous ne pouvez pas supprimer votre propre compte"
            return
        
        try:
            with SessionLocal() as session:
                success = delete_user(user_id, session)
                if success:
                    self.success_message = "Utilisateur supprimé avec succès"
                    self.load_users()
                else:
                    self.error_message = "Utilisateur non trouvé"
        except Exception as e:
            self.error_message = f"Erreur: {str(e)}"
        
        yield
