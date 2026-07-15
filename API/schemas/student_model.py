
from enum import Enum
from typing import Optional, Annotated
import uuid

from sqlmodel import SQLModel,Field

class branches(str, Enum):
    cse = "CSE"
    ece = "ECE"
    mech = "MECH"
    ce = "CE"
    ee = "EE"
    it = "IT"



class status1(str, Enum):
    added = "added"
    non_added = "not added"
    deleted = "deleted"
    not_deleted ="not deleted"
    updated="updated"
    not_updated="not updated"


class BaseUserResponse(SQLModel):
    id: uuid.UUID | None = None
    status: status1


class get_response(SQLModel):
    branch: branches
    name: str
    year: Annotated[int, Field(ge=1, le=4)]
    age: int

class post_response(BaseUserResponse):
    pass

class patch_response(BaseUserResponse):
    pass

class put_response(BaseUserResponse):
    pass


class BaseRequest(SQLModel):
    name: Annotated[str, Field(max_length=30)]
    branch: branches
    year: Annotated[int, Field(ge=1, le=4)]
    age: Annotated[int, Field(ge=18)]
     

class patch_request(SQLModel):
    name: Annotated[Optional[str], Field(max_length=30)] = None
    branch: Annotated[Optional[branches], Field()] = None
    year: Annotated[Optional[int], Field(ge=1, le=4)] = None
    age: Annotated[Optional[int], Field(ge=18)] = None
    

class post_request(BaseRequest):
    pass

class put_request(BaseRequest):
    pass

class get_request(SQLModel):
    id: uuid.UUID

class delete_response(SQLModel):
    status:status1