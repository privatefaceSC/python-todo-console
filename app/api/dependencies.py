from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
import jwt

from app.core.config import get_settings
from app.db.session import get_db
from app.services.task import TaskServices
from app.services.user import UserServices
from fastapi.security import OAuth2PasswordBearer


settings = get_settings()

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_task_service(db: Session = Depends(get_db)):
    return TaskServices(
        db=db
    )

def get_user_services(db: Session = Depends(get_db)):
    return UserServices(db)

async def get_current_user_id(access_token: str = Depends(oauth2_scheme)) -> int:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Неверный токен",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(access_token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception
    return int(user_id)