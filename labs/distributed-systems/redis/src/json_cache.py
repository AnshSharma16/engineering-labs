import asyncio
import json

import redis.asyncio as redis


async def main():
    client = redis.Redis(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True,
    )

    try:
        # Simulated database response
        user = {
            "id": 101,
            "name": "Ansh",
            "email": "ansh@gmail.com",
            "membership": "premium",
            "skills": ["Python", "FastAPI", "PostgreSQL"],
        }

        # Serialize Python dictionary into JSON
        serialized_user = json.dumps(user)

        # Store JSON in Redis for 5 minutes
        await client.set(
            "cache:user:101",
            serialized_user,
            ex=300,
        )

        print("User cached successfully")

        # Retrieve JSON from Redis
        cached_data = await client.get("cache:user:101")

        # Deserialize JSON back into Python dictionary
        if cached_data:
            retrieved_user = json.loads(cached_data)

            print("Retrieved user:", retrieved_user)
            print("Username:", retrieved_user["name"])
            print("Skills:", retrieved_user["skills"])

    finally:
        await client.delete("cache:user:101")
        await client.aclose()


if __name__ == "__main__":
    asyncio.run(main())