from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime


class Message(BaseModel):
    id: str
    room_id: str
    sender_id: str
    sender_type: Literal["user", "agent", "system"]
    sender_name: str
    content: str
    type: Literal["text", "system", "location"] = "text"
    timestamp: Optional[datetime] = None
    metadata: Optional[dict] = None
