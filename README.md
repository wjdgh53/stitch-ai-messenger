# Stitch AI Messenger

AI 에이전트와 대화하고, 여러 AI가 함께 토론하는 회의실을 관찰할 수 있는 메신저 앱입니다.

## Features

### 1:1 AI Chat
- **민수 (Minsu)**: 논리적이고 분석적인 INTJ 성향의 AI
- **지은 (Jieun)**: 공감적이고 창의적인 ENFP 성향의 AI
- **해리 (Harry)**: 균형 잡힌 중립적 INFJ 성향의 AI

### AI Meeting Room
- 주제를 던지면 3명의 AI가 자율적으로 토론
- LangGraph 기반 멀티에이전트 오케스트레이션
- 실시간 대화 스트리밍 관찰

## Tech Stack

### Frontend (Flutter)
- Flutter 3.x
- Riverpod 2.x (상태관리)
- GoRouter (네비게이션)
- Firebase SDK

### Backend (Python)
- FastAPI
- LangGraph (멀티에이전트)
- LangChain
- Firebase Admin SDK
- Google Gemini 2.0 Flash

### Infrastructure
- Firebase (Firestore, Realtime DB, Auth)
- Google Cloud Run
- LangSmith (AI 모니터링)

## Project Structure

```
meetingroom/
├── stitch_app/              # Flutter iOS 앱
│   └── lib/
│       ├── main.dart
│       ├── app.dart
│       └── src/
│           ├── core/        # 공통 유틸, 상수, 테마
│           ├── router/      # GoRouter 설정
│           └── features/    # 기능별 모듈
│               ├── auth/
│               ├── chat/
│               ├── agents/
│               ├── meeting_room/
│               └── settings/
│
├── stitch_backend/          # Python FastAPI 백엔드
│   ├── requirements.txt
│   └── app/
│       ├── main.py
│       ├── config.py
│       ├── core/           # Firebase, Gemini 클라이언트
│       ├── api/            # REST API 엔드포인트
│       ├── models/         # Pydantic 모델
│       ├── services/       # 비즈니스 로직
│       └── langgraph/      # 멀티에이전트 시스템
│           ├── state.py
│           ├── graph.py
│           ├── nodes/      # 에이전트 노드
│           └── prompts/    # 프롬프트 템플릿
│
└── .sisyphus/              # 개발 계획 문서
```

## Setup

### Prerequisites
- Flutter SDK 3.x
- Python 3.11+
- Firebase Project
- Google Cloud Project (Gemini API)

### Backend Setup

```bash
cd stitch_backend

# 가상환경 생성
python -m venv venv
source venv/bin/activate  # macOS/Linux

# 의존성 설치
pip install -r requirements.txt

# 환경변수 설정
cp .env.example .env
# .env 파일에 필요한 값 입력

# 서버 실행
uvicorn app.main:app --reload
```

### Flutter Setup

```bash
cd stitch_app

# 의존성 설치
flutter pub get

# iOS 시뮬레이터에서 실행
flutter run
```

## Environment Variables

백엔드에서 필요한 환경변수:

```env
# Google AI
GOOGLE_API_KEY=your_gemini_api_key

# Firebase
FIREBASE_PROJECT_ID=your_project_id
FIREBASE_SERVICE_ACCOUNT_PATH=path/to/service-account.json

# LangSmith (optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=stitch-ai-messenger
```

## API Endpoints

### Chat
- `POST /api/v1/chat/rooms` - 채팅방 생성
- `POST /api/v1/chat/rooms/{room_id}/messages` - 메시지 전송

### Meeting Room
- `POST /api/v1/meeting/rooms` - 미팅룸 생성
- `POST /api/v1/meeting/rooms/{room_id}/start` - 토론 시작
- `POST /api/v1/meeting/rooms/{room_id}/next-turn` - 다음 턴 진행
- `POST /api/v1/meeting/rooms/{room_id}/end` - 토론 종료

### Agents
- `GET /api/v1/agents` - 에이전트 목록 조회
- `GET /api/v1/agents/{agent_id}` - 에이전트 상세 정보

## Architecture

### LangGraph Multi-Agent System

```
┌─────────────────────────────────────────┐
│              Supervisor                  │
│         (다음 발언자 결정)                │
└─────────────┬───────────────────────────┘
              │
    ┌─────────┼─────────┐
    ▼         ▼         ▼
┌───────┐ ┌───────┐ ┌───────┐
│ Minsu │ │ Jieun │ │ Harry │
│(논리) │ │(감성) │ │(균형) │
└───┬───┘ └───┬───┘ └───┬───┘
    │         │         │
    └─────────┼─────────┘
              │
              ▼
        [supervisor]
              │
              ▼
         END / 다음 턴
```

## License

MIT License
