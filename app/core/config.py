from dataclasses import dataclass

import os
from dotenv import load_dotenv

load_dotenv()
@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    REDIS_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    CACHE_TTL_SECONDS: int
    CACHE_TASK_KEY: str
def get_settings() -> Settings:
    db_url = os.getenv("DATABASE_URL")
    redis_url = os.getenv("REDIS_URL")
    secret_key = os.getenv("SECRET_KEY")
    algorithm = os.getenv("ALGORITHM")
    cache_ttl_seconds = os.getenv("CACHE_TTL_SECONDS")
    cache_task_key = os.getenv("CACHE_TASK_KEY")
    if not db_url or not secret_key or not algorithm or not redis_url or not cache_ttl_seconds:
        raise ValueError("Не все пермененные окружения есть в .env")
    return Settings(
        DATABASE_URL = db_url,
        REDIS_URL = redis_url,
        SECRET_KEY = secret_key,
        ALGORITHM = algorithm,
        ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")),
        CACHE_TTL_SECONDS=int(cache_ttl_seconds),
        CACHE_TASK_KEY=cache_task_key
    )
