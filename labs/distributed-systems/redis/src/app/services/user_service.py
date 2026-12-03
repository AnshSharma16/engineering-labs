import json

from redis.asyncio import Redis
from redis.exceptions import RedisError

DATABASE = {
    101: {
        "id": 101,
        "name": "Ansh",
        "membership": "premium",
    }
}


async def get_user(user_id: int, client: Redis):
    key = f"cache:user:{user_id}"

    # Try Redis cache
    try:
        cached = await client.get(key)

        if cached:
            return {
                "source": "redis",
                "data": json.loads(cached),
            }

    except RedisError:
        print("Redis unavailable. Falling back to database.")

    # Database fallback
    user = DATABASE.get(user_id)

    if user is None:
        return None

    # Populate cache if Redis is available
    try:
        await client.set(key, json.dumps(user), ex=300)

    except RedisError:
        print("Could not populate Redis cache.")

    return {
        "source": "database",
        "data": user.copy(),
    }