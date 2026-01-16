from fastapi import APIRouter
from app.core.firebase_client import get_db, is_firebase_available

router = APIRouter()

# 기본 에이전트 데이터 (Firebase 없이도 동작)
DEFAULT_AGENTS = [
    {
        "id": "minsu",
        "name": "민수",
        "nameEn": "Minsu",
        "personality": "논리적이고 분석적인 INTJ",
        "description": "데이터와 사실에 기반한 논리적 분석을 좋아합니다. 문제의 본질을 파악하고 효율적인 해결책을 제시합니다.",
        "color": "#6366F1",
        "avatarUrl": None,
        "isActive": True,
        "order": 1
    },
    {
        "id": "jieun",
        "name": "지은",
        "nameEn": "Jieun",
        "personality": "공감적이고 창의적인 ENFP",
        "description": "사람들의 감정을 잘 이해하고 창의적인 아이디어를 제시합니다. 따뜻한 대화를 이끌어갑니다.",
        "color": "#EC4899",
        "avatarUrl": None,
        "isActive": True,
        "order": 2
    },
    {
        "id": "harry",
        "name": "해리",
        "nameEn": "Harry",
        "personality": "균형 잡힌 중립적 INFJ",
        "description": "다양한 관점을 종합하여 균형 잡힌 의견을 제시합니다. 깊이 있는 통찰력을 가지고 있습니다.",
        "color": "#10B981",
        "avatarUrl": None,
        "isActive": True,
        "order": 3
    }
]


@router.get("/")
async def list_agents():
    """활성화된 에이전트 목록 조회"""
    db = get_db()

    if db is not None:
        try:
            agents_ref = db.collection('agents').where('isActive', '==', True).order_by('order')
            agents = []
            for doc in agents_ref.stream():
                agent = doc.to_dict()
                agent['id'] = doc.id
                agents.append(agent)
            return {"agents": agents}
        except Exception as e:
            print(f"Firebase error: {e}")

    # Firebase 없을 때 기본 데이터 반환
    return {"agents": DEFAULT_AGENTS}


@router.get("/{agent_id}")
async def get_agent(agent_id: str):
    """특정 에이전트 정보 조회"""
    db = get_db()

    if db is not None:
        try:
            doc = db.collection('agents').document(agent_id).get()
            if doc.exists:
                agent = doc.to_dict()
                agent['id'] = doc.id
                return agent
        except Exception as e:
            print(f"Firebase error: {e}")

    # Firebase 없을 때 기본 데이터에서 찾기
    for agent in DEFAULT_AGENTS:
        if agent['id'] == agent_id:
            return agent

    return {"error": "Agent not found"}
