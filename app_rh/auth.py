"""
Service d'authentification et d'envoi d'emails OTP
"""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()


def send_otp_email(to_email: str, otp_code: str) -> bool:
    """
    Envoie un code OTP par email via Gmail SMTP
    
    Si les credentials SMTP ne sont pas configurés, affiche le code dans la console.
    Pour utiliser Gmail, configurez les variables d'environnement dans le fichier .env
    """
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = os.getenv("SMTP_PORT")
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")
    smtp_from = os.getenv("SMTP_FROM", smtp_user)
    
    # Si les credentials ne sont pas configurés, afficher dans la console
    if not all([smtp_host, smtp_port, smtp_user, smtp_password]):
        print(f"\n{'='*60}")
        print(f"📧 OTP pour {to_email}")
        print(f"{'='*60}")
        print(f"Code OTP: {otp_code}")
        print(f"Valable pendant 5 minutes")
        print(f"{'='*60}\n")
        return True
    
    try:
        # Créer le message email
        message = MIMEMultipart("alternative")
        message["Subject"] = "Code de vérification OTP - Application RH"
        message["From"] = smtp_from
        message["To"] = to_email
        
        # Corps du message en texte
        text_body = f"""
Bonjour,

Voici votre code de vérification pour l'application RH:

{otp_code}

Ce code est valable pendant 5 minutes.

Si vous n'avez pas demandé ce code, ignorez cet email.

Cordialement,
L'équipe RH
        """
        
        # Corps du message en HTML
        html_body = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            font-family: Arial, sans-serif;
            line-height: 1.6;
            color: #333;
        }}
        .container {{
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f9f9f9;
            border-radius: 10px;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
            border-radius: 10px 10px 0 0;
        }}
        .content {{
            background: white;
            padding: 30px;
            border-radius: 0 0 10px 10px;
        }}
        .otp-code {{
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
            text-align: center;
            padding: 20px;
            background: #f0f0f0;
            border-radius: 10px;
            letter-spacing: 5px;
            margin: 20px 0;
        }}
        .footer {{
            text-align: center;
            color: #666;
            font-size: 12px;
            margin-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔐 Code de Vérification</h1>
        </div>
        <div class="content">
            <p>Bonjour,</p>
            <p>Voici votre code de vérification pour l'application RH:</p>
            <div class="otp-code">{otp_code}</div>
            <p>Ce code est valable pendant <strong>5 minutes</strong>.</p>
            <p>Si vous n'avez pas demandé ce code, ignorez cet email.</p>
            <div class="footer">
                <p>Cordialement,<br>L'équipe RH</p>
            </div>
        </div>
    </div>
</body>
</html>
        """
        
        # Ajouter les deux versions du message
        part1 = MIMEText(text_body, "plain")
        part2 = MIMEText(html_body, "html")
        message.attach(part1)
        message.attach(part2)
        
        # Se connecter au serveur SMTP et envoyer l'email
        with smtplib.SMTP(smtp_host, int(smtp_port)) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.send_message(message)
        
        print(f"✅ Email OTP envoyé avec succès à {to_email}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi de l'email: {e}")
        # Fallback: afficher dans la console
        print(f"\n{'='*60}")
        print(f"📧 OTP pour {to_email} (envoi email échoué)")
        print(f"{'='*60}")
        print(f"Code OTP: {otp_code}")
        print(f"Valable pendant 5 minutes")
        print(f"{'='*60}\n")
        return True
