import smtplib
from email.mime.text import MIMEText
import os


class EmailSender:
    """Simple email sender that sends plain-text messages using SMTP."""
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = "sender_email@gmail.com"
        self.password = "Please Enter gmail App password here"

    def send_email(self, to_email: str, subject: str, body: str) -> bool:
        """Send a simple plain-text email (subject, body, to, from).

        Returns True on success, False on failure.
        """
        try:
            msg = MIMEText(body, "plain")
            msg["Subject"] = subject
            msg["From"] = self.sender_email
            msg["To"] = to_email

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.password)
                server.send_message(msg)

            return True

        except Exception as e:
            print(f"Failed to send email: {e}")
            return False


if __name__ == "__main__":
    sender = EmailSender()
    success = sender.send_email(
        to_email="receiver_email@gmail.com",
        subject="Test Subject 3",
        body="This is a simple test email.\n\nRegards,\nTest Email",
    )
    print("Email sent" if success else "Email failed")