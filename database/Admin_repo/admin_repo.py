
from sqlalchemy import select

from database.models.DBmodels import admins
from dependency.connection import sessionDep
from database.DBinteraction import get_redis

class AdminRepoistory:
    def __init__(self,session:sessionDep):
        self.session=session
    async def add_admin(self,row):
        self.session.add(row)
        await self.session.commit()
        await self.session.refresh(row)
        return row
    async def get_admin_via_email(self,email):
        result = await self.session.scalar(select(admins).where(admins.email == email))
        return result
    async def get_admins(self,id):
        row=await self.session.get(admins,id)
        return row



async def add_to_redis_blacklist(jti,ttl):
    await get_redis().set(f"blacklist:{jti}","true",ex=ttl)


async def check_in_blacklist(jti ):
    return await get_redis().get(f"blacklist:{jti}")


    
