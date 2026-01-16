from langchain_core.messages import SystemMessage, HumanMessage
from app.core.gemini_client import get_gemini_model
from app.langgraph.prompts.jieun_prompt import get_jieun_prompt


def jieun_agent_node(state: dict) -> dict:
    """지은 에이전트 노드"""
    model = get_gemini_model(temperature=0.85)  # 약간 더 높은 창의성

    system_prompt = get_jieun_prompt(state['topic'], state['stage'])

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
        "sender": "jieun",
        "senderName": "지은",
        "content": response.content,
        "timestamp": None
    }

    return {
        "messages": [new_message],
        "turn_count": state['turn_count'] + 1
    }
