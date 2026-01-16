from langgraph.graph import StateGraph, END
from app.langgraph.state import AgentState
from app.langgraph.nodes.supervisor import supervisor_node
from app.langgraph.nodes.minsu_agent import minsu_agent_node
from app.langgraph.nodes.jieun_agent import jieun_agent_node
from app.langgraph.nodes.harry_agent import harry_agent_node


def create_meeting_graph():
    """미팅룸 LangGraph 워크플로우 생성"""

    workflow = StateGraph(AgentState)

    # 노드 추가
    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("minsu", minsu_agent_node)
    workflow.add_node("jieun", jieun_agent_node)
    workflow.add_node("harry", harry_agent_node)

    # 엣지: 에이전트 -> 사회자
    workflow.add_edge("minsu", "supervisor")
    workflow.add_edge("jieun", "supervisor")
    workflow.add_edge("harry", "supervisor")

    # 조건부 엣지: 사회자 -> 다음 에이전트 또는 종료
    def route_next(state: dict):
        if state.get('stage') == 'ended':
            return END
        if state.get('turn_count', 0) >= state.get('max_turns', 20):
            return END
        return state.get('next', 'harry')

    workflow.add_conditional_edges(
        "supervisor",
        route_next,
        {
            "minsu": "minsu",
            "jieun": "jieun",
            "harry": "harry",
            END: END
        }
    )

    # 시작점 설정
    workflow.set_entry_point("supervisor")

    return workflow.compile()


# 싱글톤 그래프 인스턴스
meeting_graph = create_meeting_graph()
