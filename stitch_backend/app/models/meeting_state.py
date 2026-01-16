from pydantic import BaseModel
from typing import List, Literal, Optional
from datetime import datetime


class MeetingState(BaseModel):
    topic: str
    current_turn: Optional[str] = None
    conversation_stage: Literal["waiting", "discussing", "concluding", "ended"] = "waiting"
    turn_count: int = 0
    max_turns: int = 20
    messages_buffer: List[str] = []
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
