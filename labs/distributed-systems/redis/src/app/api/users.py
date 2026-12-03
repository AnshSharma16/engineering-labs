from fastapi import APIRouter, Depends, HTTPException
from redis.asyncio import Redis

from app.core.dependencies import get_redis
from app.services.user_service import get_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/{user_id}")
async def read_user(
    user_id: int,
    client: Redis = Depends(get_redis),
):
    user = await get_user(user_id, client)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user