import os
import smtplib

from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

load_dotenv()

SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")


def send_email(html_content):
    message = MIMEMultipart("alternative")

    message["Subject"] = "🌅 Your Daily Digest"
    message["From"] = EMAIL_ADDRESS
    message["To"] = RECIPIENT_EMAIL

    html_part = MIMEText(html_content, "html")
    message.attach(html_part)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()

            server.login(
                SMTP_USERNAME,
                SMTP_PASSWORD
            )

            server.sendmail(
                EMAIL_ADDRESS,
                RECIPIENT_EMAIL,
                message.as_string()
            )

        print("Email sent successfully!")

    except Exception as e:
        print("Email sending failed:")
        print(e)


if __name__ == "__main__":

    with open(
        "daily_digest.html",
        "r",
        encoding="utf-8"
    ) as file:
        html_content = file.read()

    send_email(html_content)