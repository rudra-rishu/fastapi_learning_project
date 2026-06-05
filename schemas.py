from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional, Annotated

class branches(str, Enum):
    cse = "CSE"
    ece = "ECE"
    mech = "MECH"
    ce = "CE"
    ee = "EE"
    it = "IT"

class genders(str, Enum):
    male = "male"
    female = "female"

class status1(str, Enum):
    added = "added"
    non_added = "not added"
    deleted = "deleted"
    not_deleted ="not deleted"


class BaseUserResponse(BaseModel):
    id: int | None = None
    status: status1


class get_response(BaseModel):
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


class BaseRequest(BaseModel):
    name: Annotated[str, Field(max_length=30)]
    branch: branches
    year: Annotated[int, Field(ge=1, le=4)]
    age: Annotated[int, Field(ge=18)]
     

class patch_request(BaseModel):
    name: Annotated[Optional[str], Field(max_length=30)] = None
    branch: Annotated[Optional[branches], Field()] = None
    year: Annotated[Optional[int], Field(ge=1, le=4)] = None
    age: Annotated[Optional[int], Field(ge=18)] = None
    

class post_request(BaseRequest):
    pass

class put_request(BaseRequest):
    pass

class get_request(BaseModel):
    id: int

class delete_response(BaseModel):
    status:status1