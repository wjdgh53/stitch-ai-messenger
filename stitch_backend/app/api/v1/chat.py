from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.services.chat_service import ChatService

router = APIRouter()


class SendMessageRequest(BaseModel):
    room_id: str
    user_id: str
    content: str


class SendMessageResponse(BaseModel):
    user_message_id: str
    ai_message_id: str
    ai_content: str


class CreateRoomRequest(BaseModel):
    user_id: str
    agent_id: str


@router.post("/send", response_model=SendMessageResponse)
async def send_message(request: SendMessageRequest):
    """1:1 채팅 메시지 전송 및 AI 응답 생성"""
    service = ChatService()
    result = await service.send_and_respond(
        room_id=request.room_id,
        user_id=request.user_id,
        content=request.content
    )
    return result


@router.post("/rooms")
async def create_room(request: CreateRoomRequest):
    """새 1:1 채팅방 생성"""
    service = ChatService()
    room = await service.create_direct_room(request.user_id, request.agent_id)
    return room
