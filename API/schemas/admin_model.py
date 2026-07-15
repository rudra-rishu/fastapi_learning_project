from enum import Enum  # noqa: F401
from typing import Optional, Annotated  # noqa: F401

from sqlmodel import SQLModel,Field  # noqa: F401
from pydantic import EmailStr

class status1(str, Enum):
    added = "added"
    non_added = "not added"
    deleted = "deleted"
    not_deleted ="not deleted"
    updated="updated"
    not_updated="not updated"
    OK="OK"

class BaseUserResponse(SQLModel):
    status:status1
    name:Annotated[Optional[str],Field()]=None
    email:Annotated[Optional[EmailStr],Field()]=None
    

class BaseRequest(SQLModel):
    email:EmailStr
    password:str
    
    



class createRequest(BaseRequest):
    name:str
    


class createResponse(BaseUserResponse):
    pass

class loginRequest(BaseRequest):
    pass

class getResponse(BaseUserResponse):
    pass
   
