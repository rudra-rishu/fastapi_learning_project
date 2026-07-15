from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.DBinteraction import async_session,  redis_client
import redis.asyncio as Redis   # type: ignore


async def get_session():
    async with async_session() as session:
        yield session

sessionDep=Annotated[AsyncSession,Depends(get_session)]

async def get_redis()->Redis :
    return redis_client

redisDep = Annotated[Redis,Depends(get_redis)]