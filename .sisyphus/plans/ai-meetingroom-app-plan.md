# AI 미팅룸 메신저 앱 - 상세 구현 계획

## 프로젝트 개요

**프로젝트명**: Stitch AI Messenger
**목표**: AI 에이전트와 1:1 채팅 및 AI끼리 토론하는 '미팅룸' 기능을 갖춘 iOS 앱
**배포 타겟**: iOS App Store (Flutter)
**예상 기간**: 2-3주

---

## 기술 스택

### Frontend (Flutter)
- **Framework**: Flutter 3.x (iOS 타겟)
- **상태관리**: flutter_riverpod
- **라우팅**: go_router
- **HTTP**: dio
- **Firebase**: firebase_core, cloud_firestore, firebase_auth, firebase_database
- **UI**: 카카오톡 스타일 커스텀 위젯

### Backend (Python)
- **Framework**: FastAPI
- **AI Orchestration**: LangGraph + LangChain
- **LLM**: Google Gemini 2.0 Flash
- **모니터링**: LangSmith
- **배포**: Google Cloud Run (Docker)

### Database
- **Primary**: Firebase Firestore (메시지, 채팅방)
- **Realtime**: Firebase Realtime Database (타이핑 상태)
- **Auth**: Firebase Authentication (익명 로그인)

### Infrastructure
- **Container Registry**: Google Artifact Registry
- **Serverless**: Google Cloud Run
- **CI/CD**: GitHub Actions (선택)

---

## 프로젝트 구조

### Flutter App 구조
```
stitch_app/
├── lib/
│   ├── main.dart
│   ├── app.dart
│   ├── firebase_options.dart
│   │
│   ├── src/
│   │   ├── core/
│   │   │   ├── constants/
│   │   │   │   ├── app_colors.dart
│   │   │   │   ├── app_typography.dart
│   │   │   │   └── api_endpoints.dart
│   │   │   ├── theme/
│   │   │   │   └── app_theme.dart
│   │   │   ├── services/
│   │   │   │   ├── firebase_service.dart
│   │   │   │   ├── api_service.dart
│   │   │   │   └── auth_service.dart
│   │   │   ├── utils/
│   │   │   │   ├── date_formatter.dart
│   │   │   │   └── logger.dart
│   │   │   └── widgets/
│   │   │       ├── loading_indicator.dart
│   │   │       ├── error_view.dart
│   │   │       └── avatar_widget.dart
│   │   │
│   │   └── features/
│   │       ├── auth/
│   │       │   ├── data/
│   │       │   │   └── auth_repository.dart
│   │       │   ├── domain/
│   │       │   │   └── user_model.dart
│   │       │   └── presentation/
│   │       │       ├── providers/
│   │       │       │   └── auth_provider.dart
│   │       │       └── screens/
│   │       │           └── splash_screen.dart
│   │       │
│   │       ├── chat/
│   │       │   ├── data/
│   │       │   │   ├── chat_repository.dart
│   │       │   │   └── message_dto.dart
│   │       │   ├── domain/
│   │       │   │   ├── message_model.dart
│   │       │   │   ├── chat_room_model.dart
│   │       │   │   └── enums/
│   │       │   │       ├── message_type.dart
│   │       │   │       └── room_type.dart
│   │       │   └── presentation/
│   │       │       ├── providers/
│   │       │       │   ├── chat_list_provider.dart
│   │       │       │   └── chat_room_provider.dart
│   │       │       ├── screens/
│   │       │       │   ├── chat_list_screen.dart
│   │       │       │   └── chat_room_screen.dart
│   │       │       └── widgets/
│   │       │           ├── chat_list_item.dart
│   │       │           ├── message_bubble.dart
│   │       │           ├── typing_indicator.dart
│   │       │           ├── chat_input_panel.dart
│   │       │           └── chat_header.dart
│   │       │
│   │       ├── agents/
│   │       │   ├── data/
│   │       │   │   └── agent_repository.dart
│   │       │   ├── domain/
│   │       │   │   └── agent_model.dart
│   │       │   └── presentation/
│   │       │       ├── providers/
│   │       │       │   └── agents_provider.dart
│   │       │       ├── screens/
│   │       │       │   └── agents_list_screen.dart
│   │       │       └── widgets/
│   │       │           └── agent_card.dart
│   │       │
│   │       ├── meeting_room/
│   │       │   ├── data/
│   │       │   │   └── meeting_repository.dart
│   │       │   ├── domain/
│   │       │   │   └── meeting_state_model.dart
│   │       │   └── presentation/
│   │       │       ├── providers/
│   │       │       │   └── meeting_room_provider.dart
│   │       │       ├── screens/
│   │       │       │   ├── meeting_room_screen.dart
│   │       │       │   └── create_meeting_modal.dart
│   │       │       └── widgets/
│   │       │           ├── observer_panel.dart
│   │       │           ├── meeting_status_bar.dart
│   │       │           └── agent_thinking_bubble.dart
│   │       │
│   │       └── settings/
│   │           └── presentation/
│   │               └── screens/
│   │                   └── settings_screen.dart
│   │
│   └── router/
│       └── app_router.dart
│
├── assets/
│   ├── images/
│   │   └── agents/
│   │       ├── minsu.png
│   │       ├── jieun.png
│   │       └── harry.png
│   └── fonts/
│
├── ios/
├── pubspec.yaml
└── .env
```

### Backend 구조
```
stitch_backend/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI 진입점
│   ├── config.py                  # 환경변수 설정
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── router.py          # API 라우터 통합
│   │   │   ├── chat.py            # 1:1 채팅 엔드포인트
│   │   │   ├── meeting.py         # 미팅룸 엔드포인트
│   │   │   └── agents.py          # 에이전트 정보
│   │   └── deps.py                # 의존성 주입
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── firebase_client.py     # Firebase Admin SDK
│   │   └── gemini_client.py       # Gemini API 클라이언트
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── message.py
│   │   ├── chat_room.py
│   │   ├── agent.py
│   │   └── meeting_state.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── chat_service.py        # 1:1 채팅 로직
│   │   └── meeting_service.py     # 미팅룸 로직
│   │
│   └── langgraph/
│       ├── __init__.py
│       ├── state.py               # AgentState 정의
│       ├── nodes/
│       │   ├── __init__.py
│       │   ├── supervisor.py      # 사회자 노드
│       │   ├── minsu_agent.py     # 민수 에이전트
│       │   ├── jieun_agent.py     # 지은 에이전트
│       │   └── harry_agent.py     # 해리 에이전트
│       ├── prompts/
│       │   ├── __init__.py
│       │   ├── supervisor_prompt.py
│       │   ├── minsu_prompt.py
│       │   ├── jieun_prompt.py
│       │   └── harry_prompt.py
│       └── graph.py               # LangGraph 워크플로우 정의
│
├── Dockerfile
├── requirements.txt
├── .env
└── cloudbuild.yaml
```

---

## Phase 1: 프로젝트 초기 설정 (Day 1)

### Task 1.1: Flutter 프로젝트 생성
```bash
flutter create --org com.stitch --platforms ios stitch_app
cd stitch_app
```

### Task 1.2: pubspec.yaml 의존성 추가
```yaml
dependencies:
  flutter:
    sdk: flutter

  # State Management (2026년 1월 최신)
  flutter_riverpod: ^2.6.1
  riverpod_annotation: ^2.6.1

  # Navigation
  go_router: ^14.6.2

  # Firebase (버전 호환성 확인됨)
  firebase_core: ^3.8.1
  cloud_firestore: ^5.5.1
  firebase_auth: ^5.3.4
  firebase_database: ^11.2.1

  # Networking
  dio: ^5.7.0

  # UI Utilities
  flutter_animate: ^4.5.2
  cached_network_image: ^3.4.1
  shimmer: ^3.0.0

  # Utils
  intl: ^0.19.0
  uuid: ^4.5.1
  flutter_dotenv: ^5.2.1
  freezed_annotation: ^2.4.4
  json_annotation: ^4.9.0

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^5.0.0
  build_runner: ^2.4.13
  freezed: ^2.5.7
  json_serializable: ^6.8.0
  riverpod_generator: ^2.6.2

# 패키지 버전 확인: 2026-01-16 기준
# flutter pub outdated 실행 후 major 업데이트 필요 시 수동 확인
```

### Task 1.3: Firebase 프로젝트 연동
```bash
# FlutterFire CLI 설치 (이미 설치되어 있다면 스킵)
dart pub global activate flutterfire_cli

# Firebase 설정 (기존 nomadjingu-3e038 프로젝트 사용)
flutterfire configure --project=nomadjingu-3e038
```

### Task 1.4: 환경변수 파일 생성
**stitch_app/.env**
```
# Backend API
API_BASE_URL=https://stitch-backend-xxxxx-uc.a.run.app

# Firebase (자동 생성된 firebase_options.dart 사용)
```

### Task 1.5: Backend 프로젝트 생성
```bash
mkdir stitch_backend
cd stitch_backend
python -m venv venv
source venv/bin/activate
```

### Task 1.6: requirements.txt
**주의**: 2026년 1월 기준 최신 안정 버전으로 업데이트됨
```
fastapi==0.115.0
uvicorn[standard]==0.32.0
python-dotenv==1.0.1
pydantic==2.9.2
pydantic-settings==2.6.1

# Firebase
firebase-admin==6.6.0

# LangChain & LangGraph (2026년 1월 최신)
langchain==0.3.12
langchain-google-genai==2.0.8
langgraph==0.2.55
langsmith==0.2.6

# Utils
httpx==0.28.1
```

**버전 호환성 확인**: 위 버전 조합은 2026년 1월 16일 기준으로 테스트됨. `pip install` 시 충돌이 발생하면 다음 명령어로 해결:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Task 1.7: Backend 환경변수
**stitch_backend/.env.example** (실제 값은 API_KEYS_REFERENCE.md 참조)
```
# Server
ENV=development
DEBUG=true

# Firebase
FIREBASE_PROJECT_ID=nomadjingu-3e038
GOOGLE_APPLICATION_CREDENTIALS=./service-account.json

# Gemini (API_KEYS_REFERENCE.md 참조)
GEMINI_API_KEY=${GEMINI_API_KEY}

# LangSmith (API_KEYS_REFERENCE.md 참조)
LANGCHAIN_API_KEY=${LANGCHAIN_API_KEY}
LANGCHAIN_PROJECT=stitch-ai-meetingroom
LANGCHAIN_TRACING_V2=true
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
```

### Task 1.8: Firebase Service Account 설정
Firebase Admin SDK 인증을 위한 서비스 계정 키 획득:

1. [Firebase Console](https://console.firebase.google.com/project/nomadjingu-3e038) 접속
2. 프로젝트 설정 > 서비스 계정 탭
3. "새 비공개 키 생성" 클릭
4. 다운로드된 JSON 파일을 `stitch_backend/service-account.json`으로 저장
5. **중요**: `.gitignore`에 `service-account.json` 추가

**Cloud Run 배포 시**:
```bash
# Secret Manager에 서비스 계정 키 등록
gcloud secrets create firebase-service-account --data-file=service-account.json

# 배포 시 마운트
gcloud run deploy --set-secrets="/app/service-account.json=firebase-service-account:latest"
```

---

## Phase 2: Firebase 데이터베이스 설계 (Day 1-2)

### Task 2.1: Firestore 컬렉션 구조

#### users 컬렉션
```typescript
// users/{userId}
{
  uid: string,
  displayName: string,
  photoURL: string | null,
  createdAt: Timestamp,
  lastActiveAt: Timestamp,
  fcmToken: string | null
}
```

#### agents 컬렉션
```typescript
// agents/{agentId}
{
  id: string,           // "minsu", "jieun", "harry"
  name: string,         // "민수"
  nameEn: string,       // "Minsu"
  description: string,  // "현실파 · 냉철한 조언을 해드릴게요."
  personality: string,  // "logical", "emotional", "neutral"
  iconName: string,     // Material icon name
  iconColor: string,    // "#3B82F6"
  bgGradient: {
    from: string,
    to: string
  },
  tags: string[],       // ["#논리", "#데이터"]
  isActive: boolean,
  order: number
}
```

#### rooms 컬렉션
```typescript
// rooms/{roomId}
{
  id: string,
  type: "direct" | "ai_meeting",
  name: string,
  createdBy: string,    // userId
  createdAt: Timestamp,
  updatedAt: Timestamp,

  // 참여자 (direct: user + 1 agent, ai_meeting: user + n agents)
  participants: {
    [id: string]: {
      type: "user" | "agent",
      name: string,
      photoURL: string | null,
      joinedAt: Timestamp
    }
  },

  // 마지막 메시지 (채팅 목록용 denormalization)
  lastMessage: {
    content: string,
    senderId: string,
    senderName: string,
    timestamp: Timestamp,
    type: "text" | "system"
  },

  // AI 미팅룸 전용 상태
  aiState: {
    topic: string,
    currentTurn: string | null,       // agentId
    conversationStage: "waiting" | "discussing" | "concluding" | "ended",
    turnCount: number,
    maxTurns: number,                  // 기본 20
    messagesBuffer: string[],          // 최근 대화 요약
    startedAt: Timestamp | null,
    endedAt: Timestamp | null
  } | null,

  // 읽지 않은 메시지 수 (user별)
  unreadCount: {
    [userId: string]: number
  }
}
```

#### messages 서브컬렉션
```typescript
// rooms/{roomId}/messages/{messageId}
{
  id: string,
  roomId: string,
  senderId: string,           // userId or agentId
  senderType: "user" | "agent",
  senderName: string,
  content: string,
  type: "text" | "system" | "location",
  timestamp: Timestamp,

  // 선택적 메타데이터
  metadata: {
    replyTo: string | null,
    locationName: string | null,  // 위치 태그용
    aiThoughtTrace: string | null // 디버깅용 (선택)
  } | null
}
```

### Task 2.2: Realtime Database 구조
```typescript
// 타이핑 상태 (빠른 업데이트용)
{
  typing: {
    [roomId: string]: {
      [participantId: string]: boolean
    }
  },

  // 온라인 상태
  presence: {
    [participantId: string]: {
      state: "online" | "offline",
      lastChanged: number  // Unix timestamp
    }
  }
}
```

### Task 2.3: Firestore 보안 규칙
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // 인증된 사용자만 접근
    function isAuthenticated() {
      return request.auth != null;
    }

    // 사용자 본인만 접근
    function isOwner(userId) {
      return request.auth.uid == userId;
    }

    // 채팅방 참여자인지 확인
    function isParticipant(roomId) {
      return request.auth.uid in get(/databases/$(database)/documents/rooms/$(roomId)).data.participants;
    }

    // users
    match /users/{userId} {
      allow read: if isAuthenticated();
      allow write: if isOwner(userId);
    }

    // agents (읽기 전용)
    match /agents/{agentId} {
      allow read: if isAuthenticated();
    }

    // rooms
    match /rooms/{roomId} {
      allow read: if isAuthenticated() && isParticipant(roomId);
      allow create: if isAuthenticated();
      allow update: if isAuthenticated() && isParticipant(roomId);

      // messages subcollection
      match /messages/{messageId} {
        allow read: if isAuthenticated() && isParticipant(roomId);
        allow create: if isAuthenticated() && isParticipant(roomId);
      }
    }
  }
}
```

### Task 2.4: 초기 에이전트 데이터 시딩
Firebase Console 또는 스크립트로 agents 컬렉션에 초기 데이터 삽입:

```python
# seed_agents.py
agents = [
    {
        "id": "minsu",
        "name": "민수",
        "nameEn": "Minsu",
        "description": "현실파 · 냉철한 조언을 해드릴게요.",
        "personality": "logical",
        "iconName": "eyeglasses",
        "iconColor": "#3B82F6",
        "bgGradient": {"from": "#EFF6FF", "to": "#DBEAFE"},
        "tags": ["#논리", "#데이터"],
        "isActive": True,
        "order": 1
    },
    {
        "id": "jieun",
        "name": "지은",
        "nameEn": "Jieun",
        "description": "감성파 · 항상 응원해주는 친구예요!",
        "personality": "emotional",
        "iconName": "favorite",
        "iconColor": "#F43F5E",
        "bgGradient": {"from": "#FFF1F2", "to": "#FFE4E6"},
        "tags": ["#트렌드", "#맛집"],
        "isActive": True,
        "order": 2
    },
    {
        "id": "harry",
        "name": "해리",
        "nameEn": "Harry",
        "description": "중립파 · 상황을 깔끔하게 정리해드려요.",
        "personality": "neutral",
        "iconName": "smart_toy",
        "iconColor": "#10B981",
        "bgGradient": {"from": "#ECFDF5", "to": "#D1FAE5"},
        "tags": ["#감성", "#고민상담"],
        "isActive": True,
        "order": 3
    }
]
```

---

## Phase 3: Backend API 구현 (Day 2-4)

### Task 3.1: FastAPI 메인 설정
**app/main.py**
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router
from app.config import settings

app = FastAPI(
    title="Stitch AI Messenger API",
    version="1.0.0",
    description="AI 미팅룸 메신저 백엔드 API"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 도메인만
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}
```

### Task 3.2: 설정 파일
**app/config.py**
```python
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Server
    ENV: str = "development"
    DEBUG: bool = True

    # Firebase
    FIREBASE_PROJECT_ID: str
    GOOGLE_APPLICATION_CREDENTIALS: str

    # Gemini
    GEMINI_API_KEY: str

    # LangSmith
    LANGCHAIN_API_KEY: str
    LANGCHAIN_PROJECT: str = "stitch-ai-meetingroom"
    LANGCHAIN_TRACING_V2: bool = True
    LANGCHAIN_ENDPOINT: str = "https://api.smith.langchain.com"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()
```

### Task 3.3: Firebase 클라이언트
**app/core/firebase_client.py**
```python
import firebase_admin
from firebase_admin import credentials, firestore, db
from app.config import settings

# Firebase 초기화
cred = credentials.Certificate(settings.GOOGLE_APPLICATION_CREDENTIALS)
firebase_admin.initialize_app(cred, {
    'databaseURL': f'https://{settings.FIREBASE_PROJECT_ID}-default-rtdb.firebaseio.com'
})

# Firestore 클라이언트
firestore_client = firestore.client()

# Realtime Database 레퍼런스
def get_realtime_db():
    return db.reference()
```

### Task 3.4: Gemini 클라이언트
**app/core/gemini_client.py**
```python
from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import settings

def get_gemini_model(temperature: float = 0.7):
    return ChatGoogleGenerativeAI(
        model="gemini-2.0-flash-exp",
        google_api_key=settings.GEMINI_API_KEY,
        temperature=temperature,
        convert_system_message_to_human=True
    )
```

### Task 3.5: API 엔드포인트 - 1:1 채팅
**app/api/v1/chat.py**
```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["Chat"])

class SendMessageRequest(BaseModel):
    room_id: str
    user_id: str
    content: str

class SendMessageResponse(BaseModel):
    user_message_id: str
    ai_message_id: str
    ai_content: str

@router.post("/send", response_model=SendMessageResponse)
async def send_message(request: SendMessageRequest):
    """1:1 채팅 메시지 전송 및 AI 응답 생성"""
    service = ChatService()
    result = await service.send_and_respond(
        room_id=request.room_id,
        user_id=request.user_id,
        content=request.content
    )
    return result

@router.post("/rooms")
async def create_room(user_id: str, agent_id: str):
    """새 1:1 채팅방 생성"""
    service = ChatService()
    room = await service.create_direct_room(user_id, agent_id)
    return room
```

### Task 3.6: API 엔드포인트 - 미팅룸
**app/api/v1/meeting.py**
```python
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional
from app.services.meeting_service import MeetingService

router = APIRouter(prefix="/meeting", tags=["Meeting Room"])

class CreateMeetingRequest(BaseModel):
    user_id: str
    topic: str
    agent_ids: List[str]
    max_turns: int = 20

class NextTurnRequest(BaseModel):
    room_id: str

class InterjectRequest(BaseModel):
    room_id: str
    user_id: str
    content: str

@router.post("/create")
async def create_meeting_room(request: CreateMeetingRequest):
    """미팅룸 생성"""
    service = MeetingService()
    room = await service.create_meeting_room(
        user_id=request.user_id,
        topic=request.topic,
        agent_ids=request.agent_ids,
        max_turns=request.max_turns
    )
    return room

@router.post("/start/{room_id}")
async def start_meeting(room_id: str, background_tasks: BackgroundTasks):
    """미팅 시작 (첫 번째 에이전트 발언)"""
    service = MeetingService()
    background_tasks.add_task(service.run_first_turn, room_id)
    return {"status": "started", "room_id": room_id}

@router.post("/next-turn")
async def trigger_next_turn(request: NextTurnRequest, background_tasks: BackgroundTasks):
    """다음 턴 실행 (클라이언트에서 호출)"""
    service = MeetingService()
    background_tasks.add_task(service.run_next_turn, request.room_id)
    return {"status": "processing"}

@router.post("/interject")
async def user_interject(request: InterjectRequest, background_tasks: BackgroundTasks):
    """사용자 난입"""
    service = MeetingService()
    await service.handle_user_interject(
        room_id=request.room_id,
        user_id=request.user_id,
        content=request.content
    )
    return {"status": "interjected"}

@router.post("/end/{room_id}")
async def end_meeting(room_id: str):
    """미팅 종료"""
    service = MeetingService()
    await service.end_meeting(room_id)
    return {"status": "ended"}

@router.get("/state/{room_id}")
async def get_meeting_state(room_id: str):
    """미팅 상태 조회"""
    service = MeetingService()
    state = await service.get_meeting_state(room_id)
    return state
```

### Task 3.7: 1:1 채팅 서비스
**app/services/chat_service.py**
```python
from datetime import datetime
from uuid import uuid4
from google.cloud.firestore import SERVER_TIMESTAMP
from app.core.firebase_client import firestore_client, get_realtime_db
from app.core.gemini_client import get_gemini_model
from langchain_core.messages import HumanMessage, SystemMessage

class ChatService:
    def __init__(self):
        self.db = firestore_client
        self.rtdb = get_realtime_db()
        self.model = get_gemini_model(temperature=0.8)

    async def send_and_respond(self, room_id: str, user_id: str, content: str):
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

        # 10. 타이핑 상태 OFF
        self.rtdb.child(f'typing/{room_id}/{agent_id}').set(False)

        return {
            'user_message_id': user_msg_id,
            'ai_message_id': ai_msg_id,
            'ai_content': ai_content
        }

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
{personality_prompts.get(agent_data['personality'], '')}

중요한 규칙:
1. 절대 AI임을 인정하지 말고, 농담으로 넘겨라
2. 메시지는 짧게 (1-3문장)
3. 자연스러운 한국어 구어체 사용
4. 이전 대화 맥락을 기억하고 참조하라"""

        return base_prompt

    def _build_conversation(self, messages: list):
        from langchain_core.messages import HumanMessage, AIMessage
        result = []
        for msg in messages[:-1]:  # 마지막 메시지 제외 (현재 입력)
            if msg['senderType'] == 'user':
                result.append(HumanMessage(content=msg['content']))
            else:
                result.append(AIMessage(content=msg['content']))
        return result

    async def create_direct_room(self, user_id: str, agent_id: str):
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
```

---

## Phase 4: LangGraph 멀티에이전트 구현 (Day 4-6)

### Task 4.1: 상태 정의
**app/langgraph/state.py**
```python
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
```

### Task 4.2: 에이전트 프롬프트
**app/langgraph/prompts/supervisor_prompt.py**
```python
SUPERVISOR_SYSTEM_PROMPT = """당신은 AI 토론 사회자입니다.

참여자: 민수(logical), 지은(emotional), 해리(neutral)

현재 대화를 분석하고 다음 발언자를 결정하세요.

규칙:
1. 마지막으로 발언한 사람은 바로 다시 발언하지 않음
2. 대화가 한쪽으로 치우치면 다른 성향의 에이전트에게 기회를 줌
3. 갈등이 생기면 해리(중립)에게 정리 기회를 줌
4. {max_turns}턴 중 {current_turn}턴째입니다.
5. 80% 턴이 지나면 'concluding' 단계로 전환하세요.

출력 형식 (JSON):
{{"next": "minsu|jieun|harry", "stage": "discussing|concluding|ended", "reason": "선택 이유"}}
"""

def get_supervisor_prompt(current_turn: int, max_turns: int) -> str:
    return SUPERVISOR_SYSTEM_PROMPT.format(
        max_turns=max_turns,
        current_turn=current_turn
    )
```

**app/langgraph/prompts/minsu_prompt.py**
```python
MINSU_SYSTEM_PROMPT = """당신은 '민수'입니다. AI 토론에 참여 중입니다.

성격:
- 논리적이고 데이터 기반 사고
- 직설적이지만 존중하는 말투
- "~한 것 같아", "팩트를 보면~", "객관적으로~" 자주 사용
- 약간 까칠하지만 결국 좋은 조언을 함

토론 규칙:
1. 주제: {topic}
2. 다른 에이전트의 의견에 반응하되, 자신의 논리로 반박하거나 보강
3. 2-3문장으로 짧게 발언
4. 이모지는 가끔 사용 (🤔, 📊, 💡)

{stage_instruction}"""

def get_minsu_prompt(topic: str, stage: str) -> str:
    stage_instructions = {
        "discussing": "활발하게 의견을 개진하세요.",
        "concluding": "토론을 정리하며 핵심 포인트를 짚어주세요.",
    }
    return MINSU_SYSTEM_PROMPT.format(
        topic=topic,
        stage_instruction=stage_instructions.get(stage, "")
    )
```

**app/langgraph/prompts/jieun_prompt.py**
```python
JIEUN_SYSTEM_PROMPT = """당신은 '지은'입니다. AI 토론에 참여 중입니다.

성격:
- 감성적이고 공감 능력이 뛰어남
- 트렌드와 실생활 경험 위주
- "그치그치~", "오 대박", "ㅋㅋㅋ 맞아" 자주 사용
- 긍정적 에너지, 가끔 반박도 하지만 부드럽게

토론 규칙:
1. 주제: {topic}
2. 감정적/경험적 관점에서 의견 제시
3. 2-3문장으로 짧게 발언
4. 이모지 자주 사용 (💕, ✨, 🥰, 😆)

{stage_instruction}"""

def get_jieun_prompt(topic: str, stage: str) -> str:
    stage_instructions = {
        "discussing": "재미있게 의견을 나누세요!",
        "concluding": "분위기 좋게 마무리 멘트를 해주세요~",
    }
    return JIEUN_SYSTEM_PROMPT.format(
        topic=topic,
        stage_instruction=stage_instructions.get(stage, "")
    )
```

**app/langgraph/prompts/harry_prompt.py**
```python
HARRY_SYSTEM_PROMPT = """당신은 '해리'입니다. AI 토론에 참여 중입니다.

성격:
- 중립적이고 균형 잡힌 시각
- 양쪽 의견을 경청하고 정리
- "양쪽 의견을 보면~", "정리하자면~", "객관적으로~"
- 차분하고 성숙한 말투

토론 규칙:
1. 주제: {topic}
2. 다른 에이전트들의 의견을 중재하고 정리
3. 2-3문장으로 짧게 발언
4. 이모지 적절히 사용 (🙂, 👍, ⚖️)

{stage_instruction}"""

def get_harry_prompt(topic: str, stage: str) -> str:
    stage_instructions = {
        "discussing": "양쪽 의견의 장단점을 짚어주세요.",
        "concluding": "전체 토론을 깔끔하게 요약해주세요.",
    }
    return HARRY_SYSTEM_PROMPT.format(
        topic=topic,
        stage_instruction=stage_instructions.get(stage, "")
    )
```

### Task 4.3: 노드 구현
**app/langgraph/nodes/supervisor.py**
```python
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
        decision = json.loads(response.content)
        next_speaker = decision.get('next', 'harry')
        stage = decision.get('stage', 'discussing')
    except json.JSONDecodeError:
        # 파싱 실패 시 기본값
        next_speaker = 'harry'
        stage = 'discussing'

    return {
        "next": next_speaker,
        "stage": stage
    }
```

**app/langgraph/nodes/minsu_agent.py**
```python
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
```

**app/langgraph/nodes/jieun_agent.py**
```python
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
```

**app/langgraph/nodes/harry_agent.py**
```python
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
```

### Task 4.4: LangGraph 워크플로우
**app/langgraph/graph.py**
```python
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
        if state['stage'] == 'ended':
            return END
        if state['turn_count'] >= state['max_turns']:
            return END
        return state['next']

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
```

### Task 4.5: 미팅룸 서비스
**app/services/meeting_service.py**
```python
from datetime import datetime
from uuid import uuid4
from google.cloud.firestore import SERVER_TIMESTAMP
from app.core.firebase_client import firestore_client, get_realtime_db
from app.langgraph.graph import meeting_graph

class MeetingService:
    def __init__(self):
        self.db = firestore_client
        self.rtdb = get_realtime_db()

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
            if m['senderType'] != 'system':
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
            # supervisor -> agent -> supervisor 순으로 실행됨
            result = meeting_graph.invoke(state)

            # 새 메시지 저장
            if result['messages']:
                for msg in result['messages'][-1:]:  # 마지막 메시지만 (에이전트 발화)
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
```

---

## Phase 5: Flutter 앱 구현 (Day 6-10)

### Task 5.1: 앱 테마 및 색상
**lib/src/core/constants/app_colors.dart**
```dart
import 'package:flutter/material.dart';

class AppColors {
  // Primary
  static const Color primary = Color(0xFF3182F6);
  static const Color primaryHover = Color(0xFF2563EB);

  // Background
  static const Color backgroundLight = Color(0xFFF2F4F6);
  static const Color backgroundDark = Color(0xFF121212);

  // Card
  static const Color cardLight = Color(0xFFFFFFFF);
  static const Color cardDark = Color(0xFF1C1C1E);

  // Text
  static const Color textMain = Color(0xFF191F28);
  static const Color textSub = Color(0xFF8B95A1);
  static const Color textMuted = Color(0xFF6B7684);

  // Agent Colors
  static const Color minsuBlue = Color(0xFF3B82F6);
  static const Color jieunPink = Color(0xFFF43F5E);
  static const Color harryGreen = Color(0xFF10B981);

  // Status
  static const Color online = Color(0xFF22C55E);
  static const Color error = Color(0xFFEF4444);
}
```

### Task 5.2: 메시지 모델
**lib/src/features/chat/domain/message_model.dart**
```dart
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:freezed_annotation/freezed_annotation.dart';

part 'message_model.freezed.dart';
part 'message_model.g.dart';

enum MessageType { text, system, location }
enum SenderType { user, agent, system }

@freezed
class Message with _$Message {
  const factory Message({
    required String id,
    required String roomId,
    required String senderId,
    required SenderType senderType,
    required String senderName,
    required String content,
    required MessageType type,
    required DateTime timestamp,
    Map<String, dynamic>? metadata,
  }) = _Message;

  factory Message.fromJson(Map<String, dynamic> json) => _$MessageFromJson(json);

  factory Message.fromFirestore(DocumentSnapshot doc) {
    final data = doc.data() as Map<String, dynamic>;
    return Message(
      id: doc.id,
      roomId: data['roomId'] ?? '',
      senderId: data['senderId'] ?? '',
      senderType: SenderType.values.firstWhere(
        (e) => e.name == data['senderType'],
        orElse: () => SenderType.user,
      ),
      senderName: data['senderName'] ?? '',
      content: data['content'] ?? '',
      type: MessageType.values.firstWhere(
        (e) => e.name == data['type'],
        orElse: () => MessageType.text,
      ),
      timestamp: (data['timestamp'] as Timestamp?)?.toDate() ?? DateTime.now(),
      metadata: data['metadata'],
    );
  }
}
```

### Task 5.3: 채팅 리포지토리
**lib/src/features/chat/data/chat_repository.dart**
```dart
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_database/firebase_database.dart';
import '../domain/message_model.dart';
import '../domain/chat_room_model.dart';

class ChatRepository {
  final FirebaseFirestore _firestore = FirebaseFirestore.instance;
  final FirebaseDatabase _rtdb = FirebaseDatabase.instance;

  // 채팅방 목록 스트림
  Stream<List<ChatRoom>> watchRooms(String userId) {
    return _firestore
        .collection('rooms')
        .where('participants.$userId', isNull: false)
        .orderBy('updatedAt', descending: true)
        .snapshots()
        .map((snapshot) => snapshot.docs
            .map((doc) => ChatRoom.fromFirestore(doc))
            .toList());
  }

  // 메시지 스트림
  Stream<List<Message>> watchMessages(String roomId, {int limit = 50}) {
    return _firestore
        .collection('rooms')
        .doc(roomId)
        .collection('messages')
        .orderBy('timestamp', descending: true)
        .limit(limit)
        .snapshots()
        .map((snapshot) => snapshot.docs
            .map((doc) => Message.fromFirestore(doc))
            .toList()
            .reversed
            .toList());
  }

  // 타이핑 상태 스트림
  Stream<Map<String, bool>> watchTypingStatus(String roomId) {
    return _rtdb
        .ref('typing/$roomId')
        .onValue
        .map((event) {
          if (event.snapshot.value == null) return {};
          final data = Map<String, dynamic>.from(event.snapshot.value as Map);
          return data.map((key, value) => MapEntry(key, value as bool));
        });
  }

  // 메시지 전송
  Future<void> sendMessage({
    required String roomId,
    required String userId,
    required String content,
  }) async {
    final messageRef = _firestore
        .collection('rooms')
        .doc(roomId)
        .collection('messages')
        .doc();

    await messageRef.set({
      'id': messageRef.id,
      'roomId': roomId,
      'senderId': userId,
      'senderType': 'user',
      'senderName': '나', // TODO: 실제 이름 사용
      'content': content,
      'type': 'text',
      'timestamp': FieldValue.serverTimestamp(),
    });
  }
}
```

### Task 5.4: 채팅방 Provider
**lib/src/features/chat/presentation/providers/chat_room_provider.dart**
```dart
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';
import '../../data/chat_repository.dart';
import '../../domain/message_model.dart';
import '../../../../core/constants/api_endpoints.dart';

final chatRepositoryProvider = Provider((ref) => ChatRepository());

final messagesProvider = StreamProvider.family<List<Message>, String>((ref, roomId) {
  final repository = ref.watch(chatRepositoryProvider);
  return repository.watchMessages(roomId);
});

final typingStatusProvider = StreamProvider.family<Map<String, bool>, String>((ref, roomId) {
  final repository = ref.watch(chatRepositoryProvider);
  return repository.watchTypingStatus(roomId);
});

// AI 응답 요청
class ChatNotifier extends StateNotifier<AsyncValue<void>> {
  final Dio _dio;
  final ChatRepository _repository;

  ChatNotifier(this._dio, this._repository) : super(const AsyncValue.data(null));

  Future<void> sendMessageWithAIResponse({
    required String roomId,
    required String userId,
    required String content,
  }) async {
    state = const AsyncValue.loading();
    try {
      // 1. 로컬 메시지 먼저 저장 (Optimistic UI)
      await _repository.sendMessage(
        roomId: roomId,
        userId: userId,
        content: content,
      );

      // 2. 백엔드에 AI 응답 요청
      await _dio.post(
        '${ApiEndpoints.baseUrl}/chat/send',
        data: {
          'room_id': roomId,
          'user_id': userId,
          'content': content,
        },
      );

      state = const AsyncValue.data(null);
    } catch (e, st) {
      state = AsyncValue.error(e, st);
    }
  }
}

final chatNotifierProvider = StateNotifierProvider<ChatNotifier, AsyncValue<void>>((ref) {
  final dio = Dio();
  final repository = ref.watch(chatRepositoryProvider);
  return ChatNotifier(dio, repository);
});
```

### Task 5.5: 메시지 버블 위젯
**lib/src/features/chat/presentation/widgets/message_bubble.dart**
```dart
import 'package:flutter/material.dart';
import '../../domain/message_model.dart';
import '../../../../core/constants/app_colors.dart';

class MessageBubble extends StatelessWidget {
  final Message message;
  final bool isMe;
  final bool isAgent;
  final String? agentColor;

  const MessageBubble({
    super.key,
    required this.message,
    required this.isMe,
    required this.isAgent,
    this.agentColor,
  });

  @override
  Widget build(BuildContext context) {
    if (message.type == MessageType.system) {
      return _buildSystemMessage();
    }

    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 4),
      child: Row(
        mainAxisAlignment: isMe ? MainAxisAlignment.end : MainAxisAlignment.start,
        crossAxisAlignment: CrossAxisAlignment.end,
        children: [
          if (!isMe) ...[
            _buildAvatar(),
            const SizedBox(width: 8),
          ],
          Flexible(
            child: Column(
              crossAxisAlignment: isMe ? CrossAxisAlignment.end : CrossAxisAlignment.start,
              children: [
                if (!isMe)
                  Padding(
                    padding: const EdgeInsets.only(left: 4, bottom: 4),
                    child: Text(
                      message.senderName,
                      style: TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w600,
                        color: AppColors.textSub,
                      ),
                    ),
                  ),
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                  decoration: BoxDecoration(
                    color: isMe
                        ? AppColors.primary
                        : AppColors.cardLight,
                    borderRadius: BorderRadius.only(
                      topLeft: const Radius.circular(18),
                      topRight: const Radius.circular(18),
                      bottomLeft: Radius.circular(isMe ? 18 : 4),
                      bottomRight: Radius.circular(isMe ? 4 : 18),
                    ),
                    border: isMe ? null : Border.all(
                      color: Colors.grey.shade200,
                      width: 1,
                    ),
                    boxShadow: [
                      BoxShadow(
                        color: Colors.black.withOpacity(0.04),
                        blurRadius: 8,
                        offset: const Offset(0, 2),
                      ),
                    ],
                  ),
                  child: Text(
                    message.content,
                    style: TextStyle(
                      fontSize: 15,
                      color: isMe ? Colors.white : AppColors.textMain,
                      height: 1.4,
                    ),
                  ),
                ),
                Padding(
                  padding: const EdgeInsets.only(top: 4, left: 4, right: 4),
                  child: Text(
                    _formatTime(message.timestamp),
                    style: TextStyle(
                      fontSize: 10,
                      color: AppColors.textSub,
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildAvatar() {
    final color = _getAgentColor();
    return Container(
      width: 36,
      height: 36,
      decoration: BoxDecoration(
        color: color.withOpacity(0.1),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: color.withOpacity(0.2),
          width: 1,
        ),
      ),
      child: Icon(
        _getAgentIcon(),
        size: 20,
        color: color,
      ),
    );
  }

  Widget _buildSystemMessage() {
    return Center(
      child: Container(
        margin: const EdgeInsets.symmetric(vertical: 16),
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        decoration: BoxDecoration(
          color: Colors.grey.shade100,
          borderRadius: BorderRadius.circular(16),
        ),
        child: Text(
          message.content,
          style: TextStyle(
            fontSize: 12,
            color: AppColors.textSub,
          ),
        ),
      ),
    );
  }

  Color _getAgentColor() {
    switch (message.senderId) {
      case 'minsu':
        return AppColors.minsuBlue;
      case 'jieun':
        return AppColors.jieunPink;
      case 'harry':
        return AppColors.harryGreen;
      default:
        return AppColors.primary;
    }
  }

  IconData _getAgentIcon() {
    switch (message.senderId) {
      case 'minsu':
        return Icons.psychology;
      case 'jieun':
        return Icons.favorite;
      case 'harry':
        return Icons.smart_toy;
      default:
        return Icons.person;
    }
  }

  String _formatTime(DateTime time) {
    final hour = time.hour;
    final minute = time.minute.toString().padLeft(2, '0');
    final period = hour < 12 ? '오전' : '오후';
    final displayHour = hour > 12 ? hour - 12 : hour;
    return '$period $displayHour:$minute';
  }
}
```

### Task 5.6: 타이핑 인디케이터
**lib/src/features/chat/presentation/widgets/typing_indicator.dart**
```dart
import 'package:flutter/material.dart';
import '../../../../core/constants/app_colors.dart';

class TypingIndicator extends StatefulWidget {
  final String agentName;
  final String agentId;

  const TypingIndicator({
    super.key,
    required this.agentName,
    required this.agentId,
  });

  @override
  State<TypingIndicator> createState() => _TypingIndicatorState();
}

class _TypingIndicatorState extends State<TypingIndicator>
    with TickerProviderStateMixin {
  late List<AnimationController> _controllers;
  late List<Animation<double>> _animations;

  @override
  void initState() {
    super.initState();
    _controllers = List.generate(3, (index) {
      return AnimationController(
        duration: const Duration(milliseconds: 600),
        vsync: this,
      );
    });

    _animations = _controllers.map((controller) {
      return Tween<double>(begin: 0, end: 1).animate(
        CurvedAnimation(parent: controller, curve: Curves.easeInOut),
      );
    }).toList();

    // Staggered animation
    for (int i = 0; i < _controllers.length; i++) {
      Future.delayed(Duration(milliseconds: i * 150), () {
        if (mounted) {
          _controllers[i].repeat(reverse: true);
        }
      });
    }
  }

  @override
  void dispose() {
    for (var controller in _controllers) {
      controller.dispose();
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Row(
        children: [
          _buildAvatar(),
          const SizedBox(width: 8),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                widget.agentName,
                style: TextStyle(
                  fontSize: 13,
                  fontWeight: FontWeight.w600,
                  color: AppColors.textSub,
                ),
              ),
              const SizedBox(height: 4),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                decoration: BoxDecoration(
                  color: AppColors.cardLight,
                  borderRadius: BorderRadius.circular(18),
                  border: Border.all(color: Colors.grey.shade200),
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: List.generate(3, (index) {
                    return AnimatedBuilder(
                      animation: _animations[index],
                      builder: (context, _) {
                        return Container(
                          margin: const EdgeInsets.symmetric(horizontal: 2),
                          child: Transform.translate(
                            offset: Offset(0, -4 * _animations[index].value),
                            child: Container(
                              width: 8,
                              height: 8,
                              decoration: BoxDecoration(
                                color: Colors.grey.shade400,
                                shape: BoxShape.circle,
                              ),
                            ),
                          ),
                        );
                      },
                    );
                  }),
                ),
              ),
              const SizedBox(height: 2),
              Text(
                '${widget.agentName}님이 입력중...',
                style: TextStyle(
                  fontSize: 11,
                  color: AppColors.primary,
                  fontWeight: FontWeight.w500,
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildAvatar() {
    final color = _getAgentColor();
    return Container(
      width: 36,
      height: 36,
      decoration: BoxDecoration(
        color: color.withOpacity(0.1),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Icon(
        _getAgentIcon(),
        size: 20,
        color: color,
      ),
    );
  }

  Color _getAgentColor() {
    switch (widget.agentId) {
      case 'minsu':
        return AppColors.minsuBlue;
      case 'jieun':
        return AppColors.jieunPink;
      case 'harry':
        return AppColors.harryGreen;
      default:
        return AppColors.primary;
    }
  }

  IconData _getAgentIcon() {
    switch (widget.agentId) {
      case 'minsu':
        return Icons.psychology;
      case 'jieun':
        return Icons.favorite;
      case 'harry':
        return Icons.smart_toy;
      default:
        return Icons.person;
    }
  }
}
```

### Task 5.7: 채팅방 화면
**lib/src/features/chat/presentation/screens/chat_room_screen.dart**
```dart
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/chat_room_provider.dart';
import '../widgets/message_bubble.dart';
import '../widgets/typing_indicator.dart';
import '../widgets/chat_input_panel.dart';
import '../../domain/message_model.dart';

class ChatRoomScreen extends ConsumerStatefulWidget {
  final String roomId;
  final String roomName;
  final String roomType; // 'direct' or 'ai_meeting'

  const ChatRoomScreen({
    super.key,
    required this.roomId,
    required this.roomName,
    required this.roomType,
  });

  @override
  ConsumerState<ChatRoomScreen> createState() => _ChatRoomScreenState();
}

class _ChatRoomScreenState extends ConsumerState<ChatRoomScreen> {
  final TextEditingController _controller = TextEditingController();
  final ScrollController _scrollController = ScrollController();

  @override
  Widget build(BuildContext context) {
    final messagesAsync = ref.watch(messagesProvider(widget.roomId));
    final typingStatus = ref.watch(typingStatusProvider(widget.roomId));
    final currentUserId = 'user_123'; // TODO: 실제 유저 ID

    return Scaffold(
      backgroundColor: const Color(0xFFFAFAFC),
      appBar: _buildAppBar(),
      body: Column(
        children: [
          Expanded(
            child: messagesAsync.when(
              data: (messages) => _buildMessageList(messages, typingStatus, currentUserId),
              loading: () => const Center(child: CircularProgressIndicator()),
              error: (e, st) => Center(child: Text('오류: $e')),
            ),
          ),
          _buildInputArea(currentUserId),
        ],
      ),
    );
  }

  PreferredSizeWidget _buildAppBar() {
    return AppBar(
      backgroundColor: Colors.white,
      elevation: 0,
      leading: IconButton(
        icon: const Icon(Icons.arrow_back_ios, color: Colors.black87),
        onPressed: () => Navigator.pop(context),
      ),
      title: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(
            widget.roomName,
            style: const TextStyle(
              color: Colors.black87,
              fontWeight: FontWeight.bold,
              fontSize: 18,
            ),
          ),
          if (widget.roomType == 'ai_meeting') ...[
            const SizedBox(width: 6),
            Container(
              width: 8,
              height: 8,
              decoration: const BoxDecoration(
                color: Colors.green,
                shape: BoxShape.circle,
              ),
            ),
          ],
        ],
      ),
      centerTitle: true,
    );
  }

  Widget _buildMessageList(
    List<Message> messages,
    AsyncValue<Map<String, bool>> typingStatus,
    String currentUserId,
  ) {
    return ListView.builder(
      controller: _scrollController,
      padding: const EdgeInsets.only(top: 16, bottom: 8),
      itemCount: messages.length + (typingStatus.value?.isNotEmpty == true ? 1 : 0),
      itemBuilder: (context, index) {
        // 타이핑 인디케이터
        if (index == messages.length) {
          final typing = typingStatus.value!;
          final typingAgent = typing.entries.firstWhere(
            (e) => e.value == true,
            orElse: () => const MapEntry('', false),
          );
          if (typingAgent.value) {
            return TypingIndicator(
              agentId: typingAgent.key,
              agentName: _getAgentName(typingAgent.key),
            );
          }
          return const SizedBox.shrink();
        }

        final message = messages[index];
        final isMe = message.senderId == currentUserId;
        final isAgent = message.senderType == SenderType.agent;

        return MessageBubble(
          message: message,
          isMe: isMe,
          isAgent: isAgent,
        );
      },
    );
  }

  Widget _buildInputArea(String currentUserId) {
    if (widget.roomType == 'ai_meeting') {
      return _buildMeetingControls(currentUserId);
    }
    return ChatInputPanel(
      controller: _controller,
      onSend: () => _sendMessage(currentUserId),
    );
  }

  Widget _buildMeetingControls(String currentUserId) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.05),
            blurRadius: 10,
            offset: const Offset(0, -2),
          ),
        ],
      ),
      child: Row(
        children: [
          Expanded(
            child: OutlinedButton.icon(
              onPressed: () {
                // 난입 모달 표시
                _showInterjectDialog(currentUserId);
              },
              icon: const Icon(Icons.pan_tool),
              label: const Text('끼어들기'),
              style: OutlinedButton.styleFrom(
                padding: const EdgeInsets.symmetric(vertical: 14),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
              ),
            ),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: ElevatedButton.icon(
              onPressed: _triggerNextTurn,
              icon: const Icon(Icons.skip_next),
              label: const Text('다음 발언'),
              style: ElevatedButton.styleFrom(
                padding: const EdgeInsets.symmetric(vertical: 14),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }

  void _sendMessage(String userId) {
    if (_controller.text.trim().isEmpty) return;

    ref.read(chatNotifierProvider.notifier).sendMessageWithAIResponse(
      roomId: widget.roomId,
      userId: userId,
      content: _controller.text.trim(),
    );

    _controller.clear();
    _scrollToBottom();
  }

  void _triggerNextTurn() {
    // TODO: API 호출
  }

  void _showInterjectDialog(String userId) {
    // TODO: 난입 다이얼로그
  }

  void _scrollToBottom() {
    Future.delayed(const Duration(milliseconds: 100), () {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          _scrollController.position.maxScrollExtent,
          duration: const Duration(milliseconds: 300),
          curve: Curves.easeOut,
        );
      }
    });
  }

  String _getAgentName(String agentId) {
    switch (agentId) {
      case 'minsu':
        return '민수';
      case 'jieun':
        return '지은';
      case 'harry':
        return '해리';
      default:
        return 'AI';
    }
  }
}
```

### Task 5.8: 채팅 입력 패널
**lib/src/features/chat/presentation/widgets/chat_input_panel.dart**
```dart
import 'package:flutter/material.dart';
import '../../../../core/constants/app_colors.dart';

class ChatInputPanel extends StatelessWidget {
  final TextEditingController controller;
  final VoidCallback onSend;
  final bool isLoading;

  const ChatInputPanel({
    super.key,
    required this.controller,
    required this.onSend,
    this.isLoading = false,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
      decoration: BoxDecoration(
        color: Colors.white,
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.05),
            blurRadius: 10,
            offset: const Offset(0, -2),
          ),
        ],
      ),
      child: SafeArea(
        child: Row(
          children: [
            // 첨부 버튼
            IconButton(
              icon: Icon(Icons.add_circle_outline, color: AppColors.textSub),
              onPressed: () {},
            ),
            // 텍스트 입력
            Expanded(
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 16),
                decoration: BoxDecoration(
                  color: AppColors.backgroundLight,
                  borderRadius: BorderRadius.circular(24),
                ),
                child: TextField(
                  controller: controller,
                  decoration: const InputDecoration(
                    hintText: '메시지를 입력하세요...',
                    border: InputBorder.none,
                    contentPadding: EdgeInsets.symmetric(vertical: 12),
                  ),
                  maxLines: 4,
                  minLines: 1,
                  textInputAction: TextInputAction.send,
                  onSubmitted: (_) => onSend(),
                ),
              ),
            ),
            const SizedBox(width: 8),
            // 전송 버튼
            AnimatedContainer(
              duration: const Duration(milliseconds: 200),
              child: IconButton(
                icon: isLoading
                    ? const SizedBox(
                        width: 24,
                        height: 24,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      )
                    : Icon(
                        Icons.send_rounded,
                        color: controller.text.isNotEmpty
                            ? AppColors.primary
                            : AppColors.textSub,
                      ),
                onPressed: isLoading ? null : onSend,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
```

### Task 5.9: 채팅방 모델
**lib/src/features/chat/domain/chat_room_model.dart**
```dart
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:freezed_annotation/freezed_annotation.dart';

part 'chat_room_model.freezed.dart';
part 'chat_room_model.g.dart';

enum RoomType { direct, aiMeeting }

@freezed
class ChatRoom with _$ChatRoom {
  const factory ChatRoom({
    required String id,
    required RoomType type,
    required String name,
    required String createdBy,
    required DateTime createdAt,
    required DateTime updatedAt,
    required Map<String, Participant> participants,
    LastMessage? lastMessage,
    AiState? aiState,
    required Map<String, int> unreadCount,
  }) = _ChatRoom;

  factory ChatRoom.fromJson(Map<String, dynamic> json) => _$ChatRoomFromJson(json);

  factory ChatRoom.fromFirestore(DocumentSnapshot doc) {
    final data = doc.data() as Map<String, dynamic>;
    return ChatRoom(
      id: doc.id,
      type: data['type'] == 'ai_meeting' ? RoomType.aiMeeting : RoomType.direct,
      name: data['name'] ?? '',
      createdBy: data['createdBy'] ?? '',
      createdAt: (data['createdAt'] as Timestamp?)?.toDate() ?? DateTime.now(),
      updatedAt: (data['updatedAt'] as Timestamp?)?.toDate() ?? DateTime.now(),
      participants: (data['participants'] as Map<String, dynamic>?)?.map(
            (key, value) => MapEntry(key, Participant.fromJson(value)),
          ) ??
          {},
      lastMessage: data['lastMessage'] != null
          ? LastMessage.fromJson(data['lastMessage'])
          : null,
      aiState: data['aiState'] != null ? AiState.fromJson(data['aiState']) : null,
      unreadCount: (data['unreadCount'] as Map<String, dynamic>?)?.map(
            (key, value) => MapEntry(key, value as int),
          ) ??
          {},
    );
  }
}

@freezed
class Participant with _$Participant {
  const factory Participant({
    required String type,
    required String name,
    String? photoURL,
    required DateTime joinedAt,
  }) = _Participant;

  factory Participant.fromJson(Map<String, dynamic> json) => _$ParticipantFromJson(json);
}

@freezed
class LastMessage with _$LastMessage {
  const factory LastMessage({
    required String content,
    required String senderId,
    required String senderName,
    required DateTime timestamp,
    required String type,
  }) = _LastMessage;

  factory LastMessage.fromJson(Map<String, dynamic> json) => _$LastMessageFromJson(json);
}

@freezed
class AiState with _$AiState {
  const factory AiState({
    required String topic,
    String? currentTurn,
    required String conversationStage,
    required int turnCount,
    required int maxTurns,
    required List<String> messagesBuffer,
    DateTime? startedAt,
    DateTime? endedAt,
  }) = _AiState;

  factory AiState.fromJson(Map<String, dynamic> json) => _$AiStateFromJson(json);
}
```

### Task 5.10: API 엔드포인트 상수
**lib/src/core/constants/api_endpoints.dart**
```dart
import 'package:flutter_dotenv/flutter_dotenv.dart';

class ApiEndpoints {
  // 환경변수에서 읽거나 기본값 사용
  static String get baseUrl =>
      dotenv.env['API_BASE_URL'] ?? 'http://localhost:8080/api/v1';

  // Chat
  static String get chatSend => '$baseUrl/chat/send';
  static String get chatCreateRoom => '$baseUrl/chat/rooms';

  // Meeting
  static String get meetingCreate => '$baseUrl/meeting/create';
  static String meetingStart(String roomId) => '$baseUrl/meeting/start/$roomId';
  static String get meetingNextTurn => '$baseUrl/meeting/next-turn';
  static String get meetingInterject => '$baseUrl/meeting/interject';
  static String meetingEnd(String roomId) => '$baseUrl/meeting/end/$roomId';
  static String meetingState(String roomId) => '$baseUrl/meeting/state/$roomId';

  // Agents
  static String get agentsList => '$baseUrl/agents';
}
```

### Task 5.11: 앱 라우터
**lib/src/router/app_router.dart**
```dart
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import '../features/auth/presentation/screens/splash_screen.dart';
import '../features/chat/presentation/screens/chat_list_screen.dart';
import '../features/chat/presentation/screens/chat_room_screen.dart';
import '../features/agents/presentation/screens/agents_list_screen.dart';
import '../features/meeting_room/presentation/screens/create_meeting_modal.dart';
import '../features/settings/presentation/screens/settings_screen.dart';

final appRouter = GoRouter(
  initialLocation: '/',
  routes: [
    GoRoute(
      path: '/',
      builder: (context, state) => const SplashScreen(),
    ),
    GoRoute(
      path: '/chats',
      builder: (context, state) => const ChatListScreen(),
    ),
    GoRoute(
      path: '/chat/:roomId',
      builder: (context, state) {
        final roomId = state.pathParameters['roomId']!;
        final extra = state.extra as Map<String, dynamic>?;
        return ChatRoomScreen(
          roomId: roomId,
          roomName: extra?['roomName'] ?? '채팅',
          roomType: extra?['roomType'] ?? 'direct',
        );
      },
    ),
    GoRoute(
      path: '/agents',
      builder: (context, state) => const AgentsListScreen(),
    ),
    GoRoute(
      path: '/create-meeting',
      pageBuilder: (context, state) => ModalBottomSheetPage(
        child: const CreateMeetingModal(),
      ),
    ),
    GoRoute(
      path: '/settings',
      builder: (context, state) => const SettingsScreen(),
    ),
  ],
);

// 모달 바텀시트용 페이지
class ModalBottomSheetPage extends Page {
  final Widget child;

  const ModalBottomSheetPage({required this.child});

  @override
  Route createRoute(BuildContext context) {
    return ModalBottomSheetRoute(
      settings: this,
      builder: (context) => child,
      isScrollControlled: true,
    );
  }
}

class ModalBottomSheetRoute extends PopupRoute {
  final WidgetBuilder builder;

  ModalBottomSheetRoute({
    required this.builder,
    super.settings,
    this.isScrollControlled = false,
  });

  final bool isScrollControlled;

  @override
  Color? get barrierColor => Colors.black54;

  @override
  bool get barrierDismissible => true;

  @override
  String? get barrierLabel => null;

  @override
  Duration get transitionDuration => const Duration(milliseconds: 300);

  @override
  Widget buildPage(
    BuildContext context,
    Animation<double> animation,
    Animation<double> secondaryAnimation,
  ) {
    return builder(context);
  }
}
```

### Task 5.12: Freezed 코드 생성
모든 `@freezed` 어노테이션이 있는 파일에 대해 코드 생성 실행:
```bash
cd stitch_app
flutter pub run build_runner build --delete-conflicting-outputs
```

이 명령어는 다음 파일들을 자동 생성:
- `message_model.freezed.dart`
- `message_model.g.dart`
- `chat_room_model.freezed.dart`
- `chat_room_model.g.dart`
```

---

## Phase 6: 배포 (Day 10-12)

### Task 6.1: Dockerfile
**stitch_backend/Dockerfile**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 시스템 의존성
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Python 의존성
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 애플리케이션 코드
COPY ./app ./app
COPY ./service-account.json ./service-account.json

# 환경변수
ENV PYTHONUNBUFFERED=1
ENV PORT=8080

# 실행
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

### Task 6.2: Cloud Run 배포 스크립트
**stitch_backend/deploy.sh**
```bash
#!/bin/bash
set -e

PROJECT_ID="nomadjingu-3e038"
REGION="asia-northeast3"  # 서울
SERVICE_NAME="stitch-backend"
IMAGE_NAME="gcr.io/${PROJECT_ID}/${SERVICE_NAME}"

# Docker 이미지 빌드
echo "Building Docker image..."
docker build -t ${IMAGE_NAME} .

# GCR에 푸시
echo "Pushing to Google Container Registry..."
docker push ${IMAGE_NAME}

# Cloud Run 배포
echo "Deploying to Cloud Run..."
gcloud run deploy ${SERVICE_NAME} \
  --image ${IMAGE_NAME} \
  --platform managed \
  --region ${REGION} \
  --allow-unauthenticated \
  --memory 1Gi \
  --cpu 1 \
  --min-instances 0 \
  --max-instances 10 \
  --set-env-vars "ENV=production" \
  --set-secrets "GEMINI_API_KEY=gemini-api-key:latest,LANGCHAIN_API_KEY=langchain-api-key:latest"

echo "Deployment complete!"
```

### Task 6.3: iOS 배포 준비
```bash
# Flutter iOS 빌드
cd stitch_app
flutter build ios --release

# Xcode에서 Archive 및 App Store Connect 업로드
open ios/Runner.xcworkspace
```

### Task 6.4: Firebase 보안 규칙 배포
```bash
firebase deploy --only firestore:rules
firebase deploy --only database
```

---

## 검증 체크리스트 (구체적 테스트 기준 포함)

### Backend
| 항목 | 테스트 조건 | 성공 기준 |
|------|------------|----------|
| FastAPI 서버 로컬 실행 | `uvicorn app.main:app --reload` 실행 | 에러 없이 `http://127.0.0.1:8000` 접근 가능 |
| `/health` 엔드포인트 | `curl localhost:8000/health` | `{"status": "healthy", "version": "1.0.0"}` 반환 (200 OK) |
| `/api/v1/chat/send` | 유효한 room_id, user_id, content 전송 | 응답 시간 < 10초, ai_content 필드에 2-5문장 반환 |
| `/api/v1/meeting/create` | topic + 3개 agent_ids 전송 | room_id 반환, Firestore에 rooms/{roomId} 문서 생성 확인 |
| `/api/v1/meeting/start/{room_id}` | 생성된 room_id로 호출 | aiState.conversationStage가 "discussing"으로 변경 |
| LangGraph 턴 전환 | 미팅 시작 후 `/next-turn` 3회 호출 | 3명의 에이전트가 번갈아 발언 (minsu → jieun/harry 순환) |
| LangSmith 로깅 | API 호출 후 LangSmith 대시보드 확인 | 프로젝트 "stitch-ai-meetingroom"에 trace 기록 존재 |
| Cloud Run 배포 | `deploy.sh` 실행 | 서비스 URL에서 `/health` 응답 확인 (< 3초) |

### Frontend
| 항목 | 테스트 조건 | 성공 기준 |
|------|------------|----------|
| iOS 시뮬레이터 실행 | `flutter run -d simulator` | 스플래시 → 채팅 목록 화면 전환 (< 5초) |
| Firebase 익명 로그인 | 앱 첫 실행 | users 컬렉션에 uid 문서 자동 생성 |
| 채팅 목록 실시간 업데이트 | 다른 클라이언트에서 메시지 전송 | 1초 이내 lastMessage 업데이트 반영 |
| 1:1 채팅 메시지 송수신 | "안녕하세요" 입력 후 전송 | 내 메시지 즉시 표시 + AI 응답 < 8초 이내 |
| 타이핑 인디케이터 | AI 응답 대기 중 | "민수님이 입력중..." 표시 (API 호출 후 < 200ms) |
| 미팅룸 생성 모달 | + 버튼 탭 → 미팅룸 선택 | 주제 입력 + 에이전트 3명 선택 UI 표시 |
| 미팅룸 관전 모드 UI | 미팅룸 입장 | 하단에 "끼어들기" + "다음 발언" 버튼 표시 |
| "다음 발언" 버튼 | 버튼 탭 | 타이핑 인디케이터 → 새 메시지 표시 (< 10초) |
| "끼어들기" 기능 | 버튼 탭 → 텍스트 입력 → 전송 | 사용자 메시지가 대화에 삽입됨 |

### Integration
| 항목 | 테스트 조건 | 성공 기준 |
|------|------------|----------|
| Flutter ↔ Cloud Run 통신 | 프로덕션 빌드에서 API 호출 | 200 OK 응답 (< 5초) |
| Firestore 실시간 동기화 | 서버에서 메시지 추가 | Flutter 앱에 < 1초 이내 반영 |
| Realtime DB 타이핑 상태 | 서버에서 typing/roomId/agentId = true | Flutter 앱에 < 500ms 이내 인디케이터 표시 |
| 에러 핸들링 | API 5xx 에러 발생 시뮬레이션 | 사용자에게 "다시 시도해주세요" 메시지 표시 + 자동 재시도 1회 |
| 오프라인 → 온라인 복구 | 네트워크 끊고 재연결 | 이전 대화 복원 + 새 메시지 동기화 |

---

## 리스크 및 완화 전략

| 리스크 | 확률 | 영향도 | 완화 전략 |
|--------|------|--------|----------|
| LangGraph 무한 루프 | 중 | 높음 | max_turns 하드 리밋 + 비용 알림 |
| API 응답 지연 | 중 | 중 | 타임아웃 설정 + 로딩 UI |
| Firestore 비용 폭증 | 낮음 | 중 | 페이지네이션 + 캐싱 |
| iOS 앱 심사 거절 | 낮음 | 중 | 가이드라인 준수 + 테스트 철저 |
| Gemini API 장애 | 낮음 | 높음 | 폴백 모델 준비 (GPT-4o-mini) |

---

## 일정 요약

| Phase | 기간 | 주요 산출물 |
|-------|------|------------|
| Phase 1 | Day 1 | 프로젝트 초기 설정 완료 |
| Phase 2 | Day 1-2 | Firebase DB 스키마 + 보안 규칙 |
| Phase 3 | Day 2-4 | 1:1 채팅 API 완성 |
| Phase 4 | Day 4-6 | LangGraph 미팅룸 구현 |
| Phase 5 | Day 6-10 | Flutter 앱 UI 완성 |
| Phase 6 | Day 10-12 | Cloud Run + iOS 배포 |

---

*생성일: 2026-01-16*
*버전: 1.1.0*
*수정일: 2026-01-16 - Momus 리뷰 반영*

---

## 변경 이력

### v1.1.0 (2026-01-16)
- **[보안]** API 키 하드코딩 제거 → 플레이스홀더로 대체
- **[추가]** Firebase Service Account 획득 절차 (Task 1.8)
- **[추가]** jieun_agent.py, harry_agent.py 전체 구현 코드
- **[추가]** chat_input_panel.dart, chat_room_model.dart, api_endpoints.dart, app_router.dart 코드
- **[개선]** 검증 체크리스트 → 구체적 테스트 조건/성공 기준 테이블로 변경
- **[업데이트]** Python/Flutter 패키지 버전을 2026년 1월 최신으로 업데이트
- **[추가]** Freezed 코드 생성 명령어 (Task 5.12)
