from langchain_core.messages import SystemMessage, HumanMessage
from app.core.gemini_client import get_gemini_model
from app.langgraph.prompts.minsu_prompt import get_minsu_prompt


def minsu_agent_node(state: dict) -> dict:
    """민수 에이전트 노드"""
    model = get_gemini_model(temperature=0.8)

    system_prompt = get_minsu_prompt(state['topic'], state['stage'])

    # 최근 대화 맥락
    recent_messages = state['messages'][-6:]
    conversation = "\n".join([
        f"{m['sender']}: {m['content']}" for m in recent_messages
    ])

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"이전 대화:\n{conversation}\n\n당신의 차례입니다. 발언하세요.")
    ]

    response = model.invoke(messages)

    new_message = {
        "sender": "minsu",
        "senderName": "민수",
        "content": response.content,
        "timestamp": None  # Firestore에서 설정
    }

    return {
        "messages": [new_message],
        "turn_count": state['turn_count'] + 1
    }
