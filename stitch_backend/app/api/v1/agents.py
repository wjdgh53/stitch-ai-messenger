from fastapi import APIRouter
from app.core.firebase_client import get_db

router = APIRouter()


@router.get("/")
async def list_agents():
    """활성화된 에이전트 목록 조회"""
    db = get_db()
    agents_ref = db.collection('agents').where('isActive', '==', True).order_by('order')
    agents = []
    for doc in agents_ref.stream():
        agent = doc.to_dict()
        agent['id'] = doc.id
        agents.append(agent)
    return {"agents": agents}


@router.get("/{agent_id}")
async def get_agent(agent_id: str):
    """특정 에이전트 정보 조회"""
    db = get_db()
    doc = db.collection('agents').document(agent_id).get()
    if doc.exists:
        agent = doc.to_dict()
        agent['id'] = doc.id
        return agent
    return {"error": "Agent not found"}
