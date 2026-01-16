import os
from typing import Optional
from app.config import settings

# Firebase 초기화 (앱 시작 시 한 번만)
_firebase_app = None
_firebase_available = False


def init_firebase():
    """Firebase 초기화 - service account 파일이 있을 때만"""
    global _firebase_app, _firebase_available

    if _firebase_app is not None:
        return _firebase_app

    # Service account 파일 경로 확인
    cred_path = getattr(settings, 'GOOGLE_APPLICATION_CREDENTIALS', None)

    if cred_path and os.path.exists(cred_path):
        try:
            import firebase_admin
            from firebase_admin import credentials

            cred = credentials.Certificate(cred_path)
            _firebase_app = firebase_admin.initialize_app(cred, {
                'databaseURL': f'https://{settings.FIREBASE_PROJECT_ID}-default-rtdb.firebaseio.com'
            })
            _firebase_available = True
            print("✅ Firebase initialized successfully")
        except Exception as e:
            print(f"⚠️ Firebase initialization failed: {e}")
            _firebase_available = False
    else:
        print("⚠️ Firebase service account not found - running without Firebase")
        _firebase_available = False

    return _firebase_app


def is_firebase_available() -> bool:
    """Firebase 사용 가능 여부 확인"""
    return _firebase_available


def get_firestore_client() -> Optional[object]:
    """Firestore 클라이언트 반환"""
    if not _firebase_available:
        init_firebase()

    if _firebase_available:
        from firebase_admin import firestore
        return firestore.client()
    return None


def get_realtime_db() -> Optional[object]:
    """Realtime Database 레퍼런스 반환"""
    if not _firebase_available:
        init_firebase()

    if _firebase_available:
        from firebase_admin import db
        return db.reference()
    return None


# 편의를 위한 싱글톤
firestore_client = None
rtdb_ref = None


def get_db() -> Optional[object]:
    global firestore_client
    if firestore_client is None:
        firestore_client = get_firestore_client()
    return firestore_client


def get_rtdb() -> Optional[object]:
    global rtdb_ref
    if rtdb_ref is None:
        rtdb_ref = get_realtime_db()
    return rtdb_ref
