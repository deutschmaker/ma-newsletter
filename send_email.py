import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path


def send_digest(md_path: Path) -> int:
    email_from = os.environ["EMAIL_FROM"]
    email_to = os.environ["EMAIL_TO"]
    app_password = os.environ["EMAIL_APP_PASSWORD"]

    msg = EmailMessage()
    msg["Subject"] = f"Mid-Atlantic M&A Digest — {md_path.stem}"
    msg["From"] = email_from
    msg["To"] = email_to
    msg.set_content(md_path.read_text(encoding="utf-8"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(email_from, app_password)
        smtp.send_message(msg)

    print(f"Sent: {md_path} -> {email_to}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 send_email.py generated/digests/YYYY-MM-DD.md")
        sys.exit(1)
    sys.exit(send_digest(Path(sys.argv[1])))
    