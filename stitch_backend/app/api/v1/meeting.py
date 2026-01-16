from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional
from app.services.meeting_service import MeetingService

router = APIRouter()


class CreateMeetingRequest(BaseModel):
    user_id: str
    topic: str
    agent_ids: List[str]
    max_turns: int = 20


class NextTurnRequest(BaseModel):
    room_id: str


class InterjectRequest(BaseModel):
    room_id: str
    user_id: str
    content: str


@router.post("/create")
async def create_meeting_room(request: CreateMeetingRequest):
    """미팅룸 생성"""
    service = MeetingService()
    room = await service.create_meeting_room(
        user_id=request.user_id,
        topic=request.topic,
        agent_ids=request.agent_ids,
        max_turns=request.max_turns
    )
    return room


@router.post("/start/{room_id}")
async def start_meeting(room_id: str, background_tasks: BackgroundTasks):
    """미팅 시작 (첫 번째 에이전트 발언)"""
    service = MeetingService()
    background_tasks.add_task(service.run_first_turn, room_id)
    return {"status": "started", "room_id": room_id}


@router.post("/next-turn")
async def trigger_next_turn(request: NextTurnRequest, background_tasks: BackgroundTasks):
    """다음 턴 실행 (클라이언트에서 호출)"""
    service = MeetingService()
    background_tasks.add_task(service.run_next_turn, request.room_id)
    return {"status": "processing"}


@router.post("/interject")
async def user_interject(request: InterjectRequest, background_tasks: BackgroundTasks):
    """사용자 난입"""
    service = MeetingService()
    await service.handle_user_interject(
        room_id=request.room_id,
        user_id=request.user_id,
        content=request.content
    )
    return {"status": "interjected"}


@router.post("/end/{room_id}")
async def end_meeting(room_id: str):
    """미팅 종료"""
    service = MeetingService()
    await service.end_meeting(room_id)
    return {"status": "ended"}


@router.get("/state/{room_id}")
async def get_meeting_state(room_id: str):
    """미팅 상태 조회"""
    service = MeetingService()
    state = await service.get_meeting_state(room_id)
    return state
