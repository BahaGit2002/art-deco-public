from typing import Optional

from pydantic import BaseModel, EmailStr


class MessageRequest(BaseModel):
    phone: str
    email: EmailStr
    message: Optional[str] = None
