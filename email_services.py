import os
import smtplib
from email.message import EmailMessage
from email.utils import formataddr
from pathlib import Path

from dotenv import load_dotenv 

load_dotenv()

EMAIL_ADDRESS = os.getenv("Email_Address")
PASSWORD = os.getenv("Password")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT"))

def send_email(recipient, name, subject, message_body):
    msg = EmailMessage()
    msg['From'] = formataddr(("Tania T", EMAIL_ADDRESS))
    msg['To'] = recipient 
    msg['Subject'] = subject
    msg.set_content(message_body)
    
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, PASSWORD)
        smtp.send_message(msg)
        print(f"✅ Email sent to {recipient} with subject: {subject}")

print("EMAIL_ADDRESS:", EMAIL_ADDRESS)
print("PASSWORD:", "✅" if PASSWORD else "❌ None")


