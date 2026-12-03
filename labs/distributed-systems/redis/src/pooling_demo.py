import asyncio

from redis_manager import redis_manager
from redis.exceptions import RedisError


async def main():
    try:
        await redis_manager.connect()

        client = redis_manager.get_client()

        # Reuse the same client for multiple operations
        await client.set("lab:pool:test", "connection-pool-working")

        value = await client.get("lab:pool:test")

        print("Retrieved:", value)

        await client.delete("lab:pool:test")

    except RedisError as exc:
        print(f"Redis operation failed: {exc}")

    finally:
        await redis_manager.close()


if __name__ == "__main__":
    asyncio.run(main())