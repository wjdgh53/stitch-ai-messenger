from datetime import datetime
from uuid import uuid4
from google.cloud.firestore import SERVER_TIMESTAMP
from app.core.firebase_client import get_db, get_rtdb
from app.langgraph.graph import meeting_graph


class MeetingService:
    def __init__(self):
        self.db = get_db()
        self.rtdb = get_rtdb()

    async def create_meeting_room(
        self,
        user_id: str,
        topic: str,
        agent_ids: list,
        max_turns: int = 20
    ):
        """미팅룸 생성"""
        # 사용자 정보
        user_doc = self.db.collection('users').document(user_id).get()
        user_data = user_doc.to_dict() if user_doc.exists else {'displayName': '사용자'}

        # 에이전트 정보 로드
        participants = {
            user_id: {
                'type': 'user',
                'name': user_data.get('displayName', '나'),
                'photoURL': user_data.get('photoURL'),
                'joinedAt': SERVER_TIMESTAMP
            }
        }

        agent_names = []
        for agent_id in agent_ids:
            agent_doc = self.db.collection('agents').document(agent_id).get()
            if agent_doc.exists:
                agent_data = agent_doc.to_dict()
                participants[agent_id] = {
                    'type': 'agent',
                    'name': agent_data['name'],
                    'photoURL': None,
                    'joinedAt': SERVER_TIMESTAMP
                }
                agent_names.append(agent_data['name'])

        room_id = str(uuid4())
        room = {
            'id': room_id,
            'type': 'ai_meeting',
            'name': topic[:20] + '...' if len(topic) > 20 else topic,
            'createdBy': user_id,
            'createdAt': SERVER_TIMESTAMP,
            'updatedAt': SERVER_TIMESTAMP,
            'participants': participants,
            'lastMessage': None,
            'aiState': {
                'topic': topic,
                'currentTurn': None,
                'conversationStage': 'waiting',
                'turnCount': 0,
                'maxTurns': max_turns,
                'messagesBuffer': [],
                'startedAt': None,
                'endedAt': None
            },
            'unreadCount': {user_id: 0}
        }

        self.db.collection('rooms').document(room_id).set(room)

        # 시스템 메시지 추가
        system_msg = {
            'id': str(uuid4()),
            'roomId': room_id,
            'senderId': 'system',
            'senderType': 'system',
            'senderName': '시스템',
            'content': f"'{topic}' 주제로 {', '.join(agent_names)}의 토론이 준비되었습니다. 시작 버튼을 눌러주세요!",
            'type': 'system',
            'timestamp': SERVER_TIMESTAMP
        }
        self.db.collection('rooms').document(room_id).collection('messages').add(system_msg)

        return room

    async def run_first_turn(self, room_id: str):
        """미팅 시작 - 첫 번째 턴 실행"""
        room_ref = self.db.collection('rooms').document(room_id)
        room = room_ref.get().to_dict()

        # 상태 업데이트
        room_ref.update({
            'aiState.conversationStage': 'discussing',
            'aiState.startedAt': SERVER_TIMESTAMP,
            'aiState.turnCount': 0
        })

        # 초기 상태 구성
        initial_state = {
            'messages': [],
            'topic': room['aiState']['topic'],
            'next': 'minsu',  # 첫 발언자
            'turn_count': 0,
            'max_turns': room['aiState']['maxTurns'],
            'stage': 'discussing',
            'room_id': room_id
        }

        # 한 턴 실행
        await self._execute_single_turn(room_id, initial_state)

    async def run_next_turn(self, room_id: str):
        """다음 턴 실행"""
        room_ref = self.db.collection('rooms').document(room_id)
        room = room_ref.get().to_dict()
        ai_state = room['aiState']

        if ai_state['conversationStage'] == 'ended':
            return

        # 최근 메시지 로드
        messages_ref = room_ref.collection('messages').order_by('timestamp').limit(50)
        messages = []
        for doc in messages_ref.stream():
            m = doc.to_dict()
            if m.get('senderType') != 'system':
                messages.append({
                    'sender': m['senderId'],
                    'senderName': m['senderName'],
                    'content': m['content']
                })

        # 현재 상태 구성
        current_state = {
            'messages': messages,
            'topic': ai_state['topic'],
            'next': ai_state['currentTurn'] or 'minsu',
            'turn_count': ai_state['turnCount'],
            'max_turns': ai_state['maxTurns'],
            'stage': ai_state['conversationStage'],
            'room_id': room_id
        }

        await self._execute_single_turn(room_id, current_state)

    async def _execute_single_turn(self, room_id: str, state: dict):
        """단일 턴 실행 및 저장"""
        room_ref = self.db.collection('rooms').document(room_id)

        # 타이핑 상태 ON
        current_agent = state['next']
        self.rtdb.child(f'typing/{room_id}/{current_agent}').set(True)

        try:
            # LangGraph 실행 (1스텝만)
            result = meeting_graph.invoke(state)

            # 새 메시지 저장
            if result.get('messages'):
                for msg in result['messages'][-1:]:  # 마지막 메시지만
                    msg_id = str(uuid4())

                    # 에이전트 정보
                    agent_doc = self.db.collection('agents').document(msg['sender']).get()
                    agent_data = agent_doc.to_dict() if agent_doc.exists else {}

                    message_doc = {
                        'id': msg_id,
                        'roomId': room_id,
                        'senderId': msg['sender'],
                        'senderType': 'agent',
                        'senderName': agent_data.get('name', msg['sender']),
                        'content': msg['content'],
                        'type': 'text',
                        'timestamp': SERVER_TIMESTAMP
                    }
                    room_ref.collection('messages').document(msg_id).set(message_doc)

                    # 마지막 메시지 업데이트
                    room_ref.update({
                        'lastMessage': {
                            'content': msg['content'][:50],
                            'senderId': msg['sender'],
                            'senderName': agent_data.get('name', msg['sender']),
                            'timestamp': SERVER_TIMESTAMP,
                            'type': 'text'
                        },
                        'updatedAt': SERVER_TIMESTAMP
                    })

            # 상태 업데이트
            room_ref.update({
                'aiState.currentTurn': result.get('next'),
                'aiState.turnCount': result.get('turn_count', state['turn_count']),
                'aiState.conversationStage': result.get('stage', 'discussing')
            })

            # 종료 체크
            if result.get('stage') == 'ended' or result.get('turn_count', 0) >= state['max_turns']:
                await self.end_meeting(room_id)

        finally:
            # 타이핑 상태 OFF
            self.rtdb.child(f'typing/{room_id}/{current_agent}').set(False)

    async def handle_user_interject(self, room_id: str, user_id: str, content: str):
        """사용자 난입 처리"""
        room_ref = self.db.collection('rooms').document(room_id)
        room = room_ref.get().to_dict()

        # 사용자 메시지 저장
        msg_id = str(uuid4())
        user_msg = {
            'id': msg_id,
            'roomId': room_id,
            'senderId': user_id,
            'senderType': 'user',
            'senderName': room['participants'][user_id]['name'],
            'content': content,
            'type': 'text',
            'timestamp': SERVER_TIMESTAMP
        }
        room_ref.collection('messages').document(msg_id).set(user_msg)

        # 상태 업데이트
        room_ref.update({
            'lastMessage': {
                'content': content[:50],
                'senderId': user_id,
                'senderName': room['participants'][user_id]['name'],
                'timestamp': SERVER_TIMESTAMP,
                'type': 'text'
            }
        })

    async def end_meeting(self, room_id: str):
        """미팅 종료"""
        room_ref = self.db.collection('rooms').document(room_id)

        # 종료 시스템 메시지
        end_msg = {
            'id': str(uuid4()),
            'roomId': room_id,
            'senderId': 'system',
            'senderType': 'system',
            'senderName': '시스템',
            'content': '토론이 종료되었습니다. 참여해주셔서 감사합니다! 🎉',
            'type': 'system',
            'timestamp': SERVER_TIMESTAMP
        }
        room_ref.collection('messages').add(end_msg)

        # 상태 업데이트
        room_ref.update({
            'aiState.conversationStage': 'ended',
            'aiState.endedAt': SERVER_TIMESTAMP
        })

    async def get_meeting_state(self, room_id: str):
        """미팅 상태 조회"""
        room = self.db.collection('rooms').document(room_id).get()
        if room.exists:
            return room.to_dict().get('aiState')
        return None
