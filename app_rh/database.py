"""
Utilitaires pour la gestion de la base de données
"""
from datetime import datetime, timedelta
import bcrypt
import random
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import reflex as rx
from .models import User, OTP


# Configuration de la base de données
DATABASE_URL = "sqlite:///app_rh.db"
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)


def init_database():
    """Initialize database and create default DRH account"""
    from .models import User, OTP
    
    # Créer toutes les tables
    rx.Model.metadata.create_all(engine)
    
    # Créer le compte DRH par défaut s'il n'existe pas
    with SessionLocal() as session:
        drh_exists = session.query(User).filter_by(email="drh@entreprise.com").first()
        if not drh_exists:
            drh_user = User(
                email="drh@entreprise.com",
                password_hash=hash_password("password123"),
                role="DRH",
                created_at=datetime.now()
            )
            session.add(drh_user)
            session.commit()
            print("✅ Compte DRH créé: drh@entreprise.com / password123")


def hash_password(password: str) -> str:
    """Hash un mot de passe avec bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(password: str, password_hash: str) -> bool:
    """Vérifie un mot de passe contre son hash"""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))


def generate_otp_code() -> str:
    """Génère un code OTP à 6 chiffres"""
    return str(random.randint(100000, 999999))


def create_otp(user_id: int, session: Session) -> str:
    """Crée un nouveau code OTP pour un utilisateur"""
    # Invalider tous les OTP précédents de cet utilisateur
    session.query(OTP).filter_by(user_id=user_id, is_used=False).update({"is_used": True})
    
    # Générer un nouveau code OTP
    code = generate_otp_code()
    expires_at = datetime.now() + timedelta(minutes=5)
    
    otp = OTP(
        user_id=user_id,
        code=code,
        expires_at=expires_at,
        is_used=False,
        created_at=datetime.now()
    )
    session.add(otp)
    session.commit()
    
    return code


def verify_otp(user_id: int, code: str, session: Session) -> bool:
    """Vérifie un code OTP"""
    otp = session.query(OTP).filter_by(
        user_id=user_id,
        code=code,
        is_used=False
    ).first()
    
    if not otp:
        return False
    
    # Vérifier l'expiration
    if datetime.now() > otp.expires_at:
        return False
    
    # Marquer comme utilisé
    otp.is_used = True
    session.commit()
    
    return True


def get_user_by_email(email: str, session: Session) -> User | None:
    """Récupère un utilisateur par email"""
    return session.query(User).filter_by(email=email).first()


def get_all_users(session: Session) -> list[User]:
    """Récupère tous les utilisateurs"""
    return session.query(User).all()


def create_user(email: str, password: str, role: str, session: Session) -> User:
    """Crée un nouveau utilisateur"""
    user = User(
        email=email,
        password_hash=hash_password(password),
        role=role,
        created_at=datetime.now()
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def update_user(user_id: int, email: str = None, password: str = None, role: str = None, session: Session = None) -> User:
    """Met à jour un utilisateur"""
    user = session.query(User).filter_by(id=user_id).first()
    if not user:
        return None
    
    if email:
        user.email = email
    if password:
        user.password_hash = hash_password(password)
    if role:
        user.role = role
    
    session.commit()
    session.refresh(user)
    return user


def delete_user(user_id: int, session: Session) -> bool:
    """Supprime un utilisateur"""
    user = session.query(User).filter_by(id=user_id).first()
    if not user:
        return False
    
    session.delete(user)
    session.commit()
    return True
