import smtplib
from email.message import EmailMessage

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr


app = FastAPI()


class ContactRequest(BaseModel):
    name: str
    email: EmailStr
    message: str


@app.post("/contact")
def contact(data: ContactRequest):
    email = EmailMessage()

    email["From"] = "noreply@example.com"
    email["To"] = "admin@example.com"
    email["Subject"] = f"Contact from {data.name}"

    email.set_content(
        f"""
Name: {data.name}
Email: {data.email}

Message:
{data.message}
"""
    )

    email.add_alternative(
        f"""
        <html>
            <body>
                <h2>New Contact</h2>

                <p><strong>Name:</strong> {data.name}</p>
                <p><strong>Email:</strong> {data.email}</p>

                <h3>Message</h3>
                <p>{data.message}</p>
            </body>
        </html>
        """,
        subtype="html"
    )

    with smtplib.SMTP("127.0.0.1", 1025) as smtp:
        smtp.send_message(email)

    return {
        "message": "Contact form submitted."
    }