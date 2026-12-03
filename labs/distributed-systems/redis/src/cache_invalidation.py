import asyncio
import json

import redis.asyncio as redis


# Simulated PostgreSQL database
DATABASE = {
    101: {
        "id": 101,
        "name": "Ansh",
        "membership": "basic",
    }
}


async def get_user(client, user_id):
    cache_key = f"cache:user:{user_id}"

    cached_user = await client.get(cache_key)

    if cached_user:
        print("CACHE HIT")
        return json.loads(cached_user)

    print("CACHE MISS: Reading database")

    user = DATABASE[user_id]

    await client.set(
        cache_key,
        json.dumps(user),
        ex=300,
    )

    return user.copy()


async def update_user_membership(client, user_id, membership):
    # 1. Update database first
    DATABASE[user_id]["membership"] = membership
    print("DATABASE UPDATED")

    # 2. Invalidate Redis cache
    cache_key = f"cache:user:{user_id}"
    await client.delete(cache_key)

    print("CACHE INVALIDATED")


async def main():
    client = redis.Redis(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True,
    )

    try:
        await client.delete("cache:user:101")

        print("\n--- FIRST READ ---")
        print(await get_user(client, 101))

        print("\n--- UPDATE DATABASE ---")
        await update_user_membership(client, 101, "premium")

        print("\n--- SECOND READ ---")
        print(await get_user(client, 101))

    finally:
        await client.delete("cache:user:101")
        await client.aclose()


if __name__ == "__main__":
    asyncio.run(main())