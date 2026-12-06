from dataclasses import dataclass

import os
from dotenv import load_dotenv

load_dotenv()
@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str | None
    SECRET_KEY: str | None
    ALGORITHM: str | None
    ACCESS_TOKEN_EXPIRE_MINUTES: int
def get_settings() -> Settings:
    db_url = os.getenv("DATABASE_URL")
    secret_key = os.getenv("SECRET_KEY")
    algorithm = os.getenv("ALGORITHM")
    if not db_url or not secret_key or not algorithm:
        raise ValueError("Не все пермененные окружения есть в .env")
    return Settings(
        DATABASE_URL = db_url,
        SECRET_KEY = secret_key,
        ALGORITHM = algorithm,
        ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")),
    )
