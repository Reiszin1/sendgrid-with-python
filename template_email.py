from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv
import os

load_dotenv()

link_url = os.getenv("LINK_URL")

email = Mail(
    from_email=os.getenv("SENDER_EMAIL"),
    to_emails=os.getenv("RECIPIENT_EMAIL"),
    subject="Teste de email",
    html_content=f"<p>Email enviado com sucesso</p> <p>Atenciosamente, equipe do sistema</p> link: <a href='{link_url}'>Google</a>",
)
