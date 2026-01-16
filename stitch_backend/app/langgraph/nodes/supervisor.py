import json
from langchain_core.messages import SystemMessage, HumanMessage
from app.core.gemini_client import get_gemini_model
from app.langgraph.prompts.supervisor_prompt import get_supervisor_prompt


def supervisor_node(state: dict) -> dict:
    """사회자 노드: 다음 발언자 결정"""
    model = get_gemini_model(temperature=0.3)  # 낮은 temperature로 일관성

    # 프롬프트 구성
    system_prompt = get_supervisor_prompt(
        current_turn=state['turn_count'],
        max_turns=state['max_turns']
    )

    # 최근 대화 요약
    recent_messages = state['messages'][-10:]  # 최근 10개
    conversation_summary = "\n".join([
        f"{m['sender']}: {m['content']}" for m in recent_messages
    ])

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"주제: {state['topic']}\n\n대화 기록:\n{conversation_summary}\n\n다음 발언자를 결정하세요.")
    ]

    response = model.invoke(messages)

    # JSON 파싱
    try:
        # JSON 추출 시도
        response_text = response.content
        # JSON 블록 찾기
        if "```json" in response_text:
            json_str = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            json_str = response_text.split("```")[1].split("```")[0].strip()
        else:
            json_str = response_text.strip()

        decision = json.loads(json_str)
        next_speaker = decision.get('next', 'harry')
        stage = decision.get('stage', 'discussing')
    except (json.JSONDecodeError, IndexError):
        # 파싱 실패 시 기본값
        next_speaker = 'harry'
        stage = 'discussing'

    return {
        "next": next_speaker,
        "stage": stage
    }
