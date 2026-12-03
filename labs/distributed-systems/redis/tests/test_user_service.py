import json

import pytest
import redis.asyncio as redis
from redis.exceptions import ConnectionError

from app.services.user_service import get_user


@pytest.mark.asyncio
async def test_cache_miss_then_hit():
    client = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True,
    )

    key = "cache:user:101"

    try:
        await client.delete(key)

        first = await get_user(101, client)
        second = await get_user(101, client)

        assert first["source"] == "database"
        assert second["source"] == "redis"
        assert second["data"]["name"] == "Ansh"

    finally:
        await client.delete(key)
        await client.aclose()


@pytest.mark.asyncio
async def test_missing_user():
    client = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True,
    )

    try:
        result = await get_user(999, client)
        assert result is None
    finally:
        await client.aclose()

@pytest.mark.asyncio
async def test_redis_failure_falls_back_to_database():
    class BrokenRedis:
        async def get(self, key):
            raise ConnectionError("Redis unavailable")

        async def set(self, key, value, ex=None):
            raise ConnectionError("Redis unavailable")

    result = await get_user(101, BrokenRedis())

    assert result["source"] == "database"
    assert result["data"]["name"] == "Ansh"