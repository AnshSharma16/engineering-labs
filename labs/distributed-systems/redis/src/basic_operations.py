import asyncio

import redis.asyncio as redis


async def main():
    client = redis.Redis(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True,
    )

    try:
        # CREATE
        await client.set("lab:user:101", "Ansh", ex=60)

        # READ
        name = await client.get("lab:user:101")
        print("User:", name)

        # CHECK EXPIRATION
        ttl = await client.ttl("lab:user:101")
        print("Remaining TTL:", ttl)

        # UPDATE
        await client.set("lab:user:101", "Ansh Sharma", ex=60)
        print("Updated:", await client.get("lab:user:101"))

        # DELETE
        await client.delete("lab:user:101")
        print("After deletion:", await client.get("lab:user:101"))

    finally:
        await client.aclose()


if __name__ == "__main__":
    asyncio.run(main())