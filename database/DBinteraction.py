
from sqlmodel import SQLModel
from database.models.DBmodels import students,admins  # noqa: F401
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker
from config import settings

import redis.asyncio as Redis   # type: ignore
from config import redis_settings




engine=create_async_engine(url=settings.database_url,echo=True)

redis_client: Redis = None

def get_redis()->Redis :
    return redis_client

async def init_redis():
    global redis_client
    redis_client = Redis.from_url(f"redis://{redis_settings.REDIS_HOST}:{redis_settings.REDIS_PORT}", decode_responses=True)


async def close_redis():
    await redis_client.close()



async_session=sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False
)

async def create_table():
    async with engine.begin() as conn: 
        await conn.run_sync(SQLModel.metadata.create_all) # run_sync is used because : create_all is a synchronous/blocking function — it doesn't know about async/await. If you call it directly in an async context, it blocks the event loop — no other coroutines can run while it's executing.
    


