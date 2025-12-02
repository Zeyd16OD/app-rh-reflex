# 🔐 Application Web RH - Python + Reflex

Application de gestion RH sécurisée développée 100% en Python avec Reflex, incluant authentification multi-facteurs (Email + OTP).

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Reflex](https://img.shields.io/badge/Reflex-0.6.5-purple)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Fonctionnalités

- 🔐 **Authentification sécurisée** : Email + Mot de passe + Code OTP
- 📧 **OTP par email** : Codes à 6 chiffres envoyés par Gmail SMTP
- 👥 **Gestion des utilisateurs** : CRUD complet (Création, Lecture, Suppression)
- 🎨 **Design moderne** : Interface avec gradients et animations
- 💾 **Base SQLite** : Aucune installation externe requise
- 🔒 **Sécurité renforcée** : Bcrypt pour mots de passe, sessions sécurisées

## 🚀 Démarrage rapide

### Prérequis
- Python 3.12+
- pip

### Installation

```bash
# Cloner le repository
git clone https://github.com/VOTRE_USERNAME/outer-interstellar.git
cd outer-interstellar

# Installer les dépendances
pip install -r requirements.txt

# Initialiser Reflex
python -m reflex init

# Lancer l'application
python -m reflex run
```

L'application sera accessible sur http://localhost:3000

### Premier compte

Un compte administrateur (DRH) est créé automatiquement:
- **Email**: `drh@entreprise.com`
- **Mot de passe**: `password123`

## 📧 Configuration Email (Optionnel)

Pour recevoir les codes OTP par email au lieu de la console:

1. Créez un mot de passe d'application Gmail sur https://myaccount.google.com/apppasswords

2. Créez un fichier `.env`:
```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=votre.email@gmail.com
SMTP_PASSWORD=votre_mot_de_passe_app
SMTP_FROM=votre.email@gmail.com
```

3. Redémarrez l'application

Consultez [GUIDE_SMTP.md](GUIDE_SMTP.md) pour plus de détails.

## 🏗️ Architecture

```
outer-interstellar/
├── app_rh/
│   ├── models.py          # Modèles User et OTP
│   ├── database.py        # CRUD et utilitaires
│   ├── auth.py            # Service email OTP
│   ├── state.py           # États Reflex
│   ├── app_rh.py          # Point d'entrée
│   └── pages/             # Pages de l'application
├── rxconfig.py            # Configuration Reflex
├── requirements.txt       # Dépendances
└── README.md
```

## 🎯 Fonctionnalités par Rôle

### DRH (Administrateur)
- ✅ Voir tous les utilisateurs
- ✅ Créer de nouveaux comptes
- ✅ Supprimer des utilisateurs
- ✅ Gérer les rôles (DRH, Superviseur, Employé)

### Superviseur
- 🚧 En développement

### Employé
- 🚧 En développement

## 🔒 Sécurité

- **Multi-factor Authentication** : Email + Password + OTP
- **Bcrypt** : Hachage sécurisé des mots de passe
- **OTP** : Codes à usage unique, expiration 5 minutes
- **Pas de signup public** : Comptes créés uniquement par DRH
- **Sessions sécurisées** : Gestion par Reflex State

## 📦 Déploiement

Consultez [DEPLOIEMENT.md](DEPLOIEMENT.md) pour déployer sur:
- Railway (Gratuit - Recommandé)
- Render (Gratuit)
- Reflex Hosting (Officiel)

## 🛠️ Technologies

- [Reflex](https://reflex.dev) - Framework Python full-stack
- [SQLite](https://www.sqlite.org) - Base de données
- [SQLAlchemy](https://www.sqlalchemy.org) - ORM
- [bcrypt](https://pypi.org/project/bcrypt/) - Hachage de mots de passe
- [python-dotenv](https://pypi.org/project/python-dotenv/) - Variables d'environnement

## 📚 Documentation

- [README.md](README.md) - Ce fichier
- [GUIDE_SMTP.md](GUIDE_SMTP.md) - Configuration email détaillée
- [DEPLOIEMENT.md](DEPLOIEMENT.md) - Guide de déploiement
- [SOLUTIONS_EMAIL.md](SOLUTIONS_EMAIL.md) - Alternatives email

## 🤝 Contribution

Les contributions sont les bienvenues! N'hésitez pas à ouvrir une issue ou une pull request.

## 📝 License

MIT License - voir LICENSE pour plus de détails

## 👨‍💻 Auteur

Créé avec ❤️ en Python + Reflex

## 🙏 Remerciements

- [Reflex](https://reflex.dev) pour le framework incroyable
- La communauté Python pour les excellentes bibliothèques
