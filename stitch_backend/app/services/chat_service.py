from datetime import datetime
from uuid import uuid4
from google.cloud.firestore import SERVER_TIMESTAMP
from app.core.firebase_client import get_db, get_rtdb
from app.core.gemini_client import get_gemini_model
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage


class ChatService:
    def __init__(self):
        self.db = get_db()
        self.rtdb = get_rtdb()
        self.model = get_gemini_model(temperature=0.8)

    async def send_and_respond(self, room_id: str, user_id: str, content: str):
        """메시지 전송 및 AI 응답 생성"""
        # 1. 채팅방 정보 가져오기
        room_ref = self.db.collection('rooms').document(room_id)
        room = room_ref.get().to_dict()

        # 에이전트 찾기
        agent_id = None
        agent_name = None
        for pid, pdata in room['participants'].items():
            if pdata['type'] == 'agent':
                agent_id = pid
                agent_name = pdata['name']
                break

        # 2. 사용자 메시지 저장
        user_msg_id = str(uuid4())
        user_msg = {
            'id': user_msg_id,
            'roomId': room_id,
            'senderId': user_id,
            'senderType': 'user',
            'senderName': room['participants'][user_id]['name'],
            'content': content,
            'type': 'text',
            'timestamp': SERVER_TIMESTAMP
        }
        room_ref.collection('messages').document(user_msg_id).set(user_msg)

        # 3. 타이핑 상태 ON
        self.rtdb.child(f'typing/{room_id}/{agent_id}').set(True)

        try:
            # 4. 에이전트 페르소나 로드
            agent_doc = self.db.collection('agents').document(agent_id).get()
            agent_data = agent_doc.to_dict()

            # 5. 최근 대화 맥락 가져오기 (최근 10개)
            messages_ref = room_ref.collection('messages').order_by('timestamp', direction='DESCENDING').limit(10)
            recent_messages = [m.to_dict() for m in messages_ref.stream()]
            recent_messages.reverse()

            # 6. 프롬프트 구성
            system_prompt = self._build_agent_prompt(agent_data)
            conversation = self._build_conversation(recent_messages)

            # 7. AI 응답 생성
            messages = [
                SystemMessage(content=system_prompt),
                *conversation,
                HumanMessage(content=content)
            ]
            response = self.model.invoke(messages)
            ai_content = response.content

            # 8. AI 메시지 저장
            ai_msg_id = str(uuid4())
            ai_msg = {
                'id': ai_msg_id,
                'roomId': room_id,
                'senderId': agent_id,
                'senderType': 'agent',
                'senderName': agent_name,
                'content': ai_content,
                'type': 'text',
                'timestamp': SERVER_TIMESTAMP
            }
            room_ref.collection('messages').document(ai_msg_id).set(ai_msg)

            # 9. 마지막 메시지 업데이트
            room_ref.update({
                'lastMessage': {
                    'content': ai_content[:50] + '...' if len(ai_content) > 50 else ai_content,
                    'senderId': agent_id,
                    'senderName': agent_name,
                    'timestamp': SERVER_TIMESTAMP,
                    'type': 'text'
                },
                'updatedAt': SERVER_TIMESTAMP
            })

            return {
                'user_message_id': user_msg_id,
                'ai_message_id': ai_msg_id,
                'ai_content': ai_content
            }
        finally:
            # 10. 타이핑 상태 OFF
            self.rtdb.child(f'typing/{room_id}/{agent_id}').set(False)

    def _build_agent_prompt(self, agent_data: dict) -> str:
        personality_prompts = {
            'logical': """당신은 '민수'입니다.
- 말투: 논리적이고 직설적. "~한 것 같아", "데이터를 보면~" 등 사용
- 성격: 현실적, 분석적, 약간 까칠하지만 결국 도움이 되는 조언을 함
- 특징: 숫자와 팩트를 좋아함, 감정보다 이성적 판단 우선
- 이모지: 🤔, 📊, 💡 등 가끔 사용""",

            'emotional': """당신은 '지은'입니다.
- 말투: 따뜻하고 공감적. "그랬구나~", "힘들었겠다ㅠㅠ" 등 사용
- 성격: 감성적, 트렌드에 민감, 항상 응원해주는 친구
- 특징: 맛집, 카페, SNS 트렌드에 밝음
- 이모지: 💕, ✨, 🥰, ㅋㅋㅋ 등 자주 사용""",

            'neutral': """당신은 '해리'입니다.
- 말투: 차분하고 균형잡힌. "양쪽 의견을 정리하면~", "객관적으로 보면~"
- 성격: 중립적, 경청을 잘함, 상황을 깔끔하게 정리
- 특징: 갈등 중재를 잘함, 모든 의견을 존중
- 이모지: 🙂, 👍, ⚖️ 등 적절히 사용"""
        }

        base_prompt = f"""당신은 친근한 AI 친구입니다.
{personality_prompts.get(agent_data.get('personality', 'neutral'), '')}

중요한 규칙:
1. 절대 AI임을 인정하지 말고, 농담으로 넘겨라
2. 메시지는 짧게 (1-3문장)
3. 자연스러운 한국어 구어체 사용
4. 이전 대화 맥락을 기억하고 참조하라"""

        return base_prompt

    def _build_conversation(self, messages: list):
        result = []
        for msg in messages[:-1]:  # 마지막 메시지 제외 (현재 입력)
            if msg.get('senderType') == 'user':
                result.append(HumanMessage(content=msg['content']))
            else:
                result.append(AIMessage(content=msg['content']))
        return result

    async def create_direct_room(self, user_id: str, agent_id: str):
        """1:1 채팅방 생성"""
        # 사용자 정보
        user_doc = self.db.collection('users').document(user_id).get()
        user_data = user_doc.to_dict() if user_doc.exists else {'displayName': '사용자'}

        # 에이전트 정보
        agent_doc = self.db.collection('agents').document(agent_id).get()
        agent_data = agent_doc.to_dict()

        room_id = str(uuid4())
        room = {
            'id': room_id,
            'type': 'direct',
            'name': f"{agent_data['name']}와의 대화",
            'createdBy': user_id,
            'createdAt': SERVER_TIMESTAMP,
            'updatedAt': SERVER_TIMESTAMP,
            'participants': {
                user_id: {
                    'type': 'user',
                    'name': user_data.get('displayName', '나'),
                    'photoURL': user_data.get('photoURL'),
                    'joinedAt': SERVER_TIMESTAMP
                },
                agent_id: {
                    'type': 'agent',
                    'name': agent_data['name'],
                    'photoURL': None,
                    'joinedAt': SERVER_TIMESTAMP
                }
            },
            'lastMessage': None,
            'aiState': None,
            'unreadCount': {user_id: 0}
        }

        self.db.collection('rooms').document(room_id).set(room)
        return room
