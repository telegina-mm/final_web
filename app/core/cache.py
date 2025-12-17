import json
from typing import Any

import redis
from redis import Redis

from app.core.config import settings

redis_client: Redis | None = None


def get_redis() -> Redis:
    global redis_client
    if redis_client is None:
        redis_client = redis.from_url(settings.redis_url, decode_responses=True)
    return redis_client


async def get_cache(key: str) -> Any | None:
    try:
        r = get_redis()
        value = r.get(key)
        if value:
            return json.loads(value)
    except Exception:
        pass
    return None


async def set_cache(key: str, value: Any, expire: int = 300) -> None:
    try:
        r = get_redis()
        r.setex(key, expire, json.dumps(value))
    except Exception:
        pass


async def delete_cache(key: str) -> None:
    try:
        r = get_redis()
        r.delete(key)
    except Exception:
        pass


async def delete_cache_pattern(pattern: str) -> None:
    try:
        r = get_redis()
        for key in r.scan_iter(match=pattern):
            r.delete(key)
    except Exception:
        pass

