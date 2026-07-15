from typing import Annotated

from fastapi import Depends, HTTPException
import jwt

from database.Admin_repo.admin_repo import AdminRepoistory


from API.serviceLayer.admin_service import serviceClass,Admin_redis_service
from dependency.connection import sessionDep
from fastapi.security import OAuth2PasswordBearer
from config import admin_settings
from database.Admin_repo.admin_repo import check_in_blacklist


    



def get_admin_repo(session:sessionDep)->AdminRepoistory:
    return AdminRepoistory(session)


repoDep=Annotated[AdminRepoistory,Depends(get_admin_repo)]

def get_admin_service(repo:repoDep) -> serviceClass:
    return serviceClass(repo)

serviceDep=Annotated[serviceClass,Depends(get_admin_service)]

def get_admin_redis_service()->Admin_redis_service:
    return Admin_redis_service()

AdminRedisServiceDep=Annotated[Admin_redis_service,Depends(get_admin_redis_service)]



oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/admin/login')


async def authenticate_token(token: str = Depends(oauth2_scheme)):
    print(token)
    token = token.replace(", Bearer", "").strip()
    try:
        payload = jwt.decode(token, admin_settings.SECRET_KEY, algorithms=[admin_settings.HEADER_ALGO])
    except jwt.PyJWTError as e:  
        print(f"JWT ERROR: {e}")
        print(f"TOKEN WAS: {token}")
        raise HTTPException(status_code=401, detail="invalid token")
    else:
        is_blacklist= await check_in_blacklist(payload.get("jti"))
        if is_blacklist:
            raise HTTPException(status_code=401,detail="inavlid token")
    return payload

def require_role(role:str):
    async def checker(payload:dict=Depends(authenticate_token)):
        if role not in payload.get("scopes",[]):
            raise HTTPException(status_code=403,detail="forbidden")
        return payload
    return checker