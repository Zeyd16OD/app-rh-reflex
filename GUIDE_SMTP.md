# 📧 Guide de configuration SMTP pour recevoir les OTP par email

## ✅ Compte créé

Votre compte a été créé avec succès:
- **Email**: zeydody@gmail.com
- **Mot de passe**: password123
- **Rôle**: Employé

## 📨 Pour recevoir les codes OTP par email (au lieu de la console)

### Étape 1: Créer un mot de passe d'application Gmail

1. Allez sur https://myaccount.google.com/apppasswords
2. Connectez-vous avec votre compte Gmail (zeydody@gmail.com)
3. Cliquez sur "Créer" ou "Generate app password"
4. Donnez un nom (ex: "App RH")
5. Copiez le mot de passe généré (format: `xxxx xxxx xxxx xxxx`)

### Étape 2: Créer le fichier .env

Dans le dossier `outer-interstellar`, créez un fichier nommé `.env` avec ce contenu:

```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=zeydody@gmail.com
SMTP_PASSWORD=xxxx xxxx xxxx xxxx
SMTP_FROM=zeydody@gmail.com
```

Remplacez `xxxx xxxx xxxx xxxx` par votre mot de passe d'application Gmail.

### Étape 3: Redémarrer l'application

```bash
# Arrêter l'application (Ctrl+C dans le terminal)

# Relancer
python -m reflex run
```

### Étape 4: Tester la réception d'email

1. Allez sur http://localhost:3000
2. Déconnectez-vous si connecté
3. Connectez-vous avec:
   - Email: zeydody@gmail.com
   - Mot de passe: password123
4. Vérifiez votre boîte mail Gmail
5. Vous devriez recevoir un email avec le code OTP!

## 🔍 Sans configuration SMTP

Si vous ne configurez pas SMTP, le code OTP continuera de s'afficher dans la console du serveur (pratique pour le développement).

## ⚠️ Sécurité

- Ne partagez JAMAIS votre mot de passe d'application
- Le fichier `.env` est ignoré par Git (déjà dans .gitignore)
- Utilisez uniquement des mots de passe d'application, pas votre vrai mot de passe Gmail
