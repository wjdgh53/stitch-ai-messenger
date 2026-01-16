from typing import Generator
from app.core.firebase_client import get_db, get_rtdb


def get_firestore():
    """Firestore 클라이언트 의존성"""
    return get_db()


def get_realtime_database():
    """Realtime Database 의존성"""
    return get_rtdb()
