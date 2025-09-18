import smtplib
from email.mime.text import MIMEText
from app.config import settings




def send_password_reset_email(to_email: str, reset_token: str) -> bool:
    if not settings.smtp_host or not settings.smtp_user or not settings.smtp_pass:
        return False

    reset_url = f"{settings.password_reset_url}?token={reset_token}"
    subject = "MyCart Password Reset"
    body = f"Use this link to reset your password:\n\n{reset_url}\n\nIf you did not request this ignore."

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = settings.smtp_from or settings.smtp_user
    msg["To"] = to_email

    try:
        server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10)
        server.starttls()
        server.login(settings.smtp_user, settings.smtp_pass)
        server.sendmail(msg["From"], [to_email], msg.as_string())
        server.quit()
        return True
    except Exception:
        # integrate logging in real app
        return False