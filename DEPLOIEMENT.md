# Guide de Déploiement - Application RH

## 🚀 Déployer sur Railway (Gratuit)

Railway offre un hébergement gratuit avec URL publique automatique.

### Étape 1: Créer un compte Railway

1. Allez sur https://railway.app
2. Cliquez sur "Start a New Project"
3. Connectez-vous avec GitHub

### Étape 2: Déployer depuis GitHub

1. Cliquez sur "Deploy from GitHub repo"
2. Sélectionnez votre repository `outer-interstellar`
3. Railway détectera automatiquement Python

### Étape 3: Configurer les variables d'environnement

Dans Railway Dashboard → Variables:

```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=zeydody@gmail.com
SMTP_PASSWORD=ijcq idoj vlsr txmj
SMTP_FROM=zeydody@gmail.com
DATABASE_URL=sqlite:///app_rh.db
```

### Étape 4: Déploiement automatique

Railway va:
- Installer les dépendances de `requirements.txt`
- Initialiser la base de données
- Lancer l'application
- Générer une URL publique (ex: `https://votre-app.up.railway.app`)

### Accès à l'application

Après déploiement, vous aurez une URL publique du type:
`https://outer-interstellar-production.up.railway.app`

---

## 📦 Alternative: Render (Gratuit aussi)

### Étape 1: Créer un compte

1. Allez sur https://render.com
2. Connectez-vous avec GitHub

### Étape 2: Nouveau Web Service

1. Cliquez "New +" → "Web Service"
2. Connectez votre repo GitHub
3. Configurez:
   - Build Command: `pip install -r requirements.txt && reflex init`
   - Start Command: `reflex run --env prod`

### Étape 3: Variables d'environnement

Ajoutez les mêmes variables que pour Railway

---

## 🔧 Alternative: Déploiement Reflex Hosting (Officiel)

Reflex a son propre service d'hébergement:

```bash
reflex deploy
```

Suivez les instructions à l'écran pour créer un compte Reflex.

---

## ⚠️ Important pour le déploiement

### 1. Base de données en production

Pour la production, vous devriez utiliser PostgreSQL au lieu de SQLite:

**Sur Railway:**
- Ajoutez un service PostgreSQL (gratuit)
- Railway vous donnera une DATABASE_URL
- Modifiez `rxconfig.py` pour utiliser cette URL

### 2. Sécurité

- Les variables d'environnement sont dans Railway/Render
- Ne jamais commit le fichier `.env`
- Utilisez des mots de passe forts en production

### 3. SMTP en production

- Continuez avec Gmail SMTP
- Ou utilisez SendGrid/Resend pour plus de fiabilité

---

## 📊 Comparaison des plateformes

| Plateforme | Gratuit | Facilité | Base de données | Recommandation |
|------------|---------|----------|-----------------|----------------|
| **Railway** | Oui (500h/mois) | ⭐⭐⭐⭐⭐ | PostgreSQL inclus | 🥇 MEILLEUR |
| **Render** | Oui (limité) | ⭐⭐⭐⭐ | PostgreSQL payant | 🥈 Bon |
| **Reflex Hosting** | Non | ⭐⭐⭐⭐⭐ | Géré | 🥉 Payant |

---

## 🎯 Je recommande Railway

**Pourquoi:**
- Le plus simple à configurer
- Gratuit généreusement
- PostgreSQL inclus gratuitement
- Déploiement automatique depuis GitHub
- URL HTTPS automatique
- Logs en temps réel

**Temps estimé: 10 minutes!**
