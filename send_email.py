import smtplib, ssl
import os

def send_email(message):
    smtp_server = "smtp.gmail.com"
    port = 465

    sender = "drussellopez@gmail.com"
    password = os.getenv("EMAIL_DAILY_NEWS_PASSWORD")
    recipient = "rlopez@russellopez.com"

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(smtp_server, port, context=context) as server:
        server.login(sender, password)
        server.sendmail(sender, recipient, message)

if __name__ == "__main__":
    send_email("Testing email")