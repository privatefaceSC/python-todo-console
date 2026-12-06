from app.core.config import get_settings
import jwt
from app.core.token import create_access_token, create_refresh_token

settings = get_settings()

def creation_new_tokens(refresh_token: str) -> dict:
    try:
        payload = jwt.decode(refresh_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")

        new_access = create_access_token(data={"sub": user_id})
        new_refresh = create_refresh_token(data={"sub": user_id})

        return {"access_token": new_access, "refresh_token": new_refresh}
    except jwt.PyJWTError:
        raise ValueError("Токен просрочен или неверен")
