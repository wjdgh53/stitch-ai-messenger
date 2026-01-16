from pydantic import BaseModel
from typing import List, Optional


class BgGradient(BaseModel):
    from_color: str
    to_color: str


class Agent(BaseModel):
    id: str
    name: str
    name_en: str
    description: str
    personality: str  # "logical", "emotional", "neutral"
    icon_name: str
    icon_color: str
    bg_gradient: Optional[BgGradient] = None
    tags: List[str] = []
    is_active: bool = True
    order: int = 0
