from langchain_core.messages import SystemMessage, HumanMessage
from app.core.gemini_client import get_gemini_model
from app.langgraph.prompts.harry_prompt import get_harry_prompt


def harry_agent_node(state: dict) -> dict:
    """해리 에이전트 노드"""
    model = get_gemini_model(temperature=0.7)  # 균형잡힌 온도

    system_prompt = get_harry_prompt(state['topic'], state['stage'])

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
        "sender": "harry",
        "senderName": "해리",
        "content": response.content,
        "timestamp": None
    }

    return {
        "messages": [new_message],
        "turn_count": state['turn_count'] + 1
    }
