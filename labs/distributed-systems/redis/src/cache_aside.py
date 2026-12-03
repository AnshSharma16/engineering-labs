import asyncio
import json

import redis.asyncio as redis


# Simulated database query
async def get_user_from_database(user_id: int) -> dict:
    print("DATABASE HIT: Fetching user...")

    await asyncio.sleep(1)  # Simulate database latency

    return {
        "id": user_id,
        "name": "Ansh",
        "email": "ansh@gmail.com",
    }


async def get_user(client: redis.Redis, user_id: int) -> dict:
    cache_key = f"cache:user:{user_id}"

    # 1. Check Redis first
    cached_user = await client.get(cache_key)

    if cached_user:
        print("CACHE HIT")
        return json.loads(cached_user)

    # 2. Cache miss: query database
    print("CACHE MISS")

    user = await get_user_from_database(user_id)

    # 3. Store database result in Redis
    await client.set(
        cache_key,
        json.dumps(user),
        ex=300,
    )

    return user


async def main():
    client = redis.Redis(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True,
    )

    try:
        # Remove previous cached data for a clean experiment
        await client.delete("cache:user:101")

        print("\n--- FIRST REQUEST ---")
        user1 = await get_user(client, 101)
        print("Result:", user1)

        print("\n--- SECOND REQUEST ---")
        user2 = await get_user(client, 101)
        print("Result:", user2)

    finally:
        await client.delete("cache:user:101")
        await client.aclose()


if __name__ == "__main__":
    asyncio.run(main())