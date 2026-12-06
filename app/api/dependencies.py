from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
import jwt
from app.db.session import get_db
from app.services.task import TaskServices
from app.services.user import UserServices
from fastapi.security import OAuth2PasswordBearer
import os
from dotenv import load_dotenv


load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15"))

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_task_service(db: Session = Depends(get_db)):
    return TaskServices(db)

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