from typing import TypedDict, Annotated, Literal, List
import operator


class AgentState(TypedDict):
    """LangGraph 상태 정의"""
    messages: Annotated[List[dict], operator.add]  # 대화 기록
    topic: str                                      # 토론 주제
    next: str                                       # 다음 발언자
    turn_count: int                                 # 현재 턴
    max_turns: int                                  # 최대 턴
    stage: Literal["discussing", "concluding", "ended"]
    room_id: str                                    # Firestore 연동용
