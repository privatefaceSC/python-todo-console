import json

from redis import Redis



class CacheRedis:
    def __init__(self, redis_url: str, cache_ttl_seconds: int | None = None):
        self.redis = Redis.from_url(redis_url, decode_responses=True)
        self.cache_ttl_seconds = cache_ttl_seconds

    def set(self, key: str, value: list[dict], user_id) -> None:
        self.redis.set(f"{key}:{user_id}", json.dumps(value), ex=self.cache_ttl_seconds)

    def get(self, key: str, user_id: int) -> list[dict] | None:
        cache = self.redis.get(f"{key}:{user_id}")
        if cache is not None:
            return json.loads(cache)
        return None

    def delete(self, key, user_id) -> None:
        self.redis.delete(f"{key}:{user_id}")