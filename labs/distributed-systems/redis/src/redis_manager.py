import os

import redis.asyncio as redis
from redis.asyncio import Redis


class RedisManager:
    def __init__(self):
        self.client: Redis | None = None

    async def connect(self):
        redis_url = os.getenv(
            "REDIS_URL",
            "redis://localhost:6379/0",
        )

        self.client = redis.from_url(
            redis_url,
            decode_responses=True,
            max_connections=10,
            socket_connect_timeout=2,
            socket_timeout=2,
            health_check_interval=30,
        )

        # Verify connectivity
        await self.client.ping()
        print("Redis connection established")

    async def close(self):
        if self.client:
            await self.client.aclose()
            self.client = None
            print("Redis connection closed")

    def get_client(self) -> Redis:
        if self.client is None:
            raise RuntimeError("Redis is not connected")

        return self.client


redis_manager = RedisManager()