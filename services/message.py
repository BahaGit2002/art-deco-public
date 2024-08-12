import smtplib
from email.mime.text import MIMEText

from fastapi import HTTPException


def send_email(to_email: str, subject: str, body: str):
    from_email = "baktiarzaksylykov22@gmail.com"
    password = "akyhxtbhrxooynau"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(from_email, password)
            server.sendmail(from_email, to_email, msg.as_string())
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to send email")
