from sqlmodel import SQLModel,Field,Relationship
from typing import Annotated, List,Optional
from API.schemas.student_model import branches
from pydantic import EmailStr
import uuid


class students(SQLModel,table=True):
    __tablename__="students_table"
    id:Optional[uuid.UUID]=Field(default_factory=uuid.uuid4,primary_key=True)
    name:str
    branch:branches
    year:Annotated[int,Field(ge=1 ,le=4)]
    age:Annotated[int,Field(ge=18)]
    added_by: Optional[uuid.UUID] = Field(default=None, foreign_key="admins_table.id")
    admins:Optional["admins"]=Relationship(back_populates="students")
    


class admins(SQLModel,table=True):
    __tablename__="admins_table"
    id:Optional[uuid.UUID]=Field(default_factory=uuid.uuid4,primary_key=True)
    name:str
    email:EmailStr
    password_hash:str
    students:List["students"] = Relationship(back_populates= "admins")