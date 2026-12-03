from redis.asyncio import Redis

from app.core.redis_manager import redis_manager


def get_redis() -> Redis:
    return redis_manager.get_client()