from datetime import datetime, timedelta, timezone
import jwt

from app.core.config import get_settings

settings = get_settings()

def create_access_token(data: dict):
    user_id_copy = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    user_id_copy.update({"exp": expire, "type": "access"})
    return jwt.encode(user_id_copy, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def create_refresh_token(data: dict):
    user_id_copy = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=30)
    user_id_copy.update({"exp": expire, "type": "refresh"})
    return jwt.encode(user_id_copy, settings.SECRET_KEY, algorithm=settings.ALGORITHM)