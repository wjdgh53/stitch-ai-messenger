from pydantic import BaseModel
from typing import Optional, Dict, List, Literal
from datetime import datetime


class Participant(BaseModel):
    type: Literal["user", "agent"]
    name: str
    photo_url: Optional[str] = None
    joined_at: Optional[datetime] = None


class LastMessage(BaseModel):
    content: str
    sender_id: str
    sender_name: str
    timestamp: Optional[datetime] = None
    type: str = "text"


class AiState(BaseModel):
    topic: str
    current_turn: Optional[str] = None
    conversation_stage: Literal["waiting", "discussing", "concluding", "ended"] = "waiting"
    turn_count: int = 0
    max_turns: int = 20
    messages_buffer: List[str] = []
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None


class ChatRoom(BaseModel):
    id: str
    type: Literal["direct", "ai_meeting"]
    name: str
    created_by: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    participants: Dict[str, Participant] = {}
    last_message: Optional[LastMessage] = None
    ai_state: Optional[AiState] = None
    unread_count: Dict[str, int] = {}
