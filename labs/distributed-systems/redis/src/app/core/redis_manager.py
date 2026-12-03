import os

import redis.asyncio as redis
from redis.asyncio import Redis


class RedisManager:
    def __init__(self):
        self.client: Redis | None = None

    async def connect(self):
        self.client = redis.from_url(
            os.getenv(
                "REDIS_URL",
                "redis://localhost:6379/0",
            ),
            decode_responses=True,
            max_connections=10,
            socket_connect_timeout=2,
            socket_timeout=2,
        )

        await self.client.ping()
        print("Redis connected")

    async def close(self):
        if self.client:
            await self.client.aclose()
            self.client = None
            print("Redis disconnected")

    def get_client(self) -> Redis:
        if self.client is None:
            raise RuntimeError("Redis is not connected")

        return self.client


redis_manager = RedisManager()