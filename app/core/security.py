from datetime import datetime, timedelta
from typing import Any

from jose import JWTError, jwt

from app.core.config import settings


def verify_password(plain_password: str, stored_password: str) -> bool:
    # Простая проверка пароля без хеширования (для лабораторной работы)
    return plain_password == stored_password


def get_password_hash(password: str) -> str:
    # Просто возвращаем пароль как есть (без хеширования для лабораторной работы)
    return password


def create_access_token(data: dict[str, Any], expires_delta: timedelta | None = None) -> str:
    # Простой токен - просто возвращаем user_id как строку (для лабораторной работы)
    user_id = data.get("sub")
    if user_id:
        return str(user_id)
    return "1"  # Fallback


def decode_access_token(token: str) -> dict[str, Any] | None:
    # Простая декодировка - просто возвращаем user_id из токена (для лабораторной работы)
    try:
        user_id = int(token)
        return {"sub": user_id}
    except (ValueError, TypeError):
        return None

