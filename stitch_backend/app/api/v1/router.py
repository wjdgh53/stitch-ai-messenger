from fastapi import APIRouter
from app.api.v1 import chat, meeting, agents

api_router = APIRouter()

api_router.include_router(chat.router, prefix="/chat", tags=["Chat"])
api_router.include_router(meeting.router, prefix="/meeting", tags=["Meeting Room"])
api_router.include_router(agents.router, prefix="/agents", tags=["Agents"])
