from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from template_email import email
import os

load_dotenv()

chave_api_sendgrid = os.getenv("SENDGRID_API_KEY")
sendgrid_client = SendGridAPIClient(chave_api_sendgrid)
try:
    response = sendgrid_client.send(email)

    print("--------------------------------")
    print(response)
    print(response.status_code)
    print(response.body)
    print(response.headers)
    print("--------------------------------")

except Exception as e:
    print(e)
