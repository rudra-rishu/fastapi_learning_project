
import time

from fastapi import HTTPException
import jwt

from config import admin_settings
from database.models.DBmodels import admins

from argon2 import PasswordHasher

from utilities.admin_utlity import get_access_token

from sqlalchemy.exc import SQLAlchemyError
from database.Admin_repo.admin_repo import  add_to_redis_blacklist


ph = PasswordHasher()



class InvalidCredentials(Exception):
    pass


class serviceClass:
    
    def __init__(self, repo):
        self.repo=repo
    def hash_password(self,password: str) -> str:
        return ph.hash(password)
    
    async def create(self,details)->dict|None:

        row=admins(
            **details.model_dump(exclude={"password"}),
            password_hash=self.hash_password(details.password)

            )
        
        try:
            added_row= await self.repo.add_admin(row)
        except SQLAlchemyError as e:
            print(f"database error: {e}")
            return None
        else:
            return { "name": row.name , "email":added_row.email}
    

    async def get_token(self,email,password,scopes)->str:
        result = await self.repo.get_admin_via_email(email)

        if not result:
            raise InvalidCredentials()
        if not ph.verify(result.password_hash, password):
             raise InvalidCredentials()
        
        token = get_access_token(result.name,result.id,scopes)

        return token

    async def get_the_admin(self,id:int):
        row=await self.repo.get_admins(id)
        if row is None:
            raise HTTPException(status_code=404,detail="no such admin exist")
        return row
    
class Admin_redis_service:
    async def add_to_blacklist(self,token):
        token = token.replace(", Bearer", "").strip()
        payload = jwt.decode(token, admin_settings.SECRET_KEY, algorithms=[admin_settings.HEADER_ALGO])
        jti=payload.get("jti")
        exp=payload.get("exp")
        ttl=exp - int(time.time())
        await add_to_redis_blacklist(jti,ttl)


        
        

        



