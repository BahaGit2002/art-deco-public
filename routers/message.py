from fastapi import APIRouter

from schemas.message import MessageRequest
from services.message import send_email

router = APIRouter(
    prefix="/message",
    tags=["message"],
)


@router.post("/")
async def message_create(request: MessageRequest):
    """
    Create a new message and send it via email.

    Args:
        request (MessageRequest): The request body containing phone, email,
        and message.

    Returns:
        dict: A dictionary with a confirmation message.
    """
    subject = "New Message from {}".format(request.phone)
    body = "Phone: {}\nEmail: {}".format(
        request.phone, request.email
    )
    if request.message:
        body += "\nMessage: {}".format(request.message)
    send_email(request.email, subject, body)
    return {"message": "Message created and email sent"}
