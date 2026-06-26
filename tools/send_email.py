from email.message import EmailMessage
import smtplib
import os

def send_email(message):
    from_address = os.getenv("FROM_EMAIL")
    password = os.getenv("EMAIL_PASSWORD")
    to_address = os.getenv("TO_EMAIL")
    msg = EmailMessage()
    msg['From'] = from_address
    msg['To'] = to_address
    msg['Subject'] = 'Agent CV: Contact User'

    msg.set_content(message)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(from_address, password)
        smtp.send_message(msg)
