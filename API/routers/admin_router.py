
from typing import Annotated

import uuid

from API.schemas.admin_model import createRequest, createResponse, getResponse
from fastapi import APIRouter, HTTPException 
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm

from dependency.admin_Dep import oauth2_scheme


from API.serviceLayer.admin_service import InvalidCredentials
from dependency.admin_Dep import serviceDep ,AdminRedisServiceDep
router=APIRouter(prefix="/admin", tags=["admin"])

@router.post("/",response_model=createResponse)
async def create_admin(details:createRequest,service:serviceDep):
    # print(f"password-{details.password}")
    res= await service.create(details)
    if not res:
        return {"status":"not_added"}
    else:
        return{"status":"added","name":res["name"], "email":res["email"] }

@router.post("/login")
async def login_user(info:Annotated[OAuth2PasswordRequestForm,Depends()],service:serviceDep):
    try:
        token = await service.get_token(info.username, info.password, info.scopes)

    except InvalidCredentials:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )
    else:
        return token

@router.get("/", response_model=getResponse)
async def get_admin(id:uuid.UUID,service:serviceDep):
    row=await service.get_the_admin(id)
    return {"status":"OK","name":row.name,"email":row.email,}


@router.post("/logout")
async def logout(service:AdminRedisServiceDep,token=Depends(oauth2_scheme)):
    try:
        await service.add_to_blacklist(token)
    except Exception as e:
        print(e)
        return {"status":"not able to log out "}
    return {"status":"logged out"}
    
    
    





    


 