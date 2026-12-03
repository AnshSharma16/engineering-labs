from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.redis_manager import redis_manager
from app.api.users import router as users_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Application startup
    await redis_manager.connect()

    yield

    # Application shutdown
    await redis_manager.close()


app = FastAPI(
    title="Redis Learning API",
    lifespan=lifespan,
)
app.include_router(users_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/redis-health")
async def redis_health():
    client = redis_manager.get_client()

    response = await client.ping()

    return {
        "redis": "connected" if response else "disconnected"
    }