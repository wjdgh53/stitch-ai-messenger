import firebase_admin
from firebase_admin import credentials, firestore, db
from app.config import settings

# Firebase 초기화 (앱 시작 시 한 번만)
_firebase_app = None


def init_firebase():
    global _firebase_app
    if _firebase_app is None:
        cred = credentials.Certificate(settings.GOOGLE_APPLICATION_CREDENTIALS)
        _firebase_app = firebase_admin.initialize_app(cred, {
            'databaseURL': f'https://{settings.FIREBASE_PROJECT_ID}-default-rtdb.firebaseio.com'
        })
    return _firebase_app


def get_firestore_client():
    """Firestore 클라이언트 반환"""
    init_firebase()
    return firestore.client()


def get_realtime_db():
    """Realtime Database 레퍼런스 반환"""
    init_firebase()
    return db.reference()


# 편의를 위한 싱글톤
firestore_client = None
rtdb_ref = None


def get_db():
    global firestore_client
    if firestore_client is None:
        firestore_client = get_firestore_client()
    return firestore_client


def get_rtdb():
    global rtdb_ref
    if rtdb_ref is None:
        rtdb_ref = get_realtime_db()
    return rtdb_ref
