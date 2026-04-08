from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from dotenv import load_dotenv
import os

load_dotenv()


# 🔹 Save report as PDF
def save_report_pdf(report: str, filename="report.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    for line in report.split("\n"):
        content.append(Paragraph(line, styles["Normal"]))

    doc.build(content)

    return f"Report saved as {filename}"


def send_email(report: str, receiver_email: str):
    sender_email = os.getenv("EMAIL")
    password = os.getenv("EMAIL_PASSWORD")  

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = "AI Career Report"

    msg.attach(MIMEText(report, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.send_message(msg)
        server.quit()

        return f"Report sent to {receiver_email}"

    except Exception as e:
        return f"Failed to send email: {str(e)}"