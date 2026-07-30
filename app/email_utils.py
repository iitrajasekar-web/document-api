from fastapi_mail import (
    FastMail,
    MessageSchema,
    ConnectionConfig
)

from pydantic import EmailStr
from dotenv import load_dotenv
import os


load_dotenv()


# ==========================
# Email Configuration
# ==========================

conf = ConnectionConfig(

    MAIL_USERNAME=os.getenv(
        "MAIL_USERNAME"
    ),

    MAIL_PASSWORD=os.getenv(
        "MAIL_PASSWORD"
    ),

    MAIL_FROM=os.getenv(
        "MAIL_FROM"
    ),

    MAIL_PORT=587,

    MAIL_SERVER="smtp.gmail.com",

    MAIL_FROM_NAME="Document Management API",

    MAIL_STARTTLS=True,

    MAIL_SSL_TLS=False,

    USE_CREDENTIALS=True
)



# ==========================
# Send Email Function
# ==========================

async def send_upload_email(
    email: EmailStr,
    filename: str
):

    message = MessageSchema(

        subject="Document Uploaded Successfully",

        recipients=[
            email
        ],

        body=f"""
        Hello,

        Your document has been uploaded successfully.

        File Name:
        {filename}

        Thank you.
        """,

        subtype="plain"
    )


    fm = FastMail(conf)


    await fm.send_message(
        message
    )