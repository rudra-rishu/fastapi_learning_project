from sqlmodel import SQLModel,Field
from typing import Annotated
from .APImodels import branches




class students(SQLModel,table=True):
    __tablename__="students_table"
    id:Annotated[int, Field(default=None ,primary_key=True)]
    name:str
    branch:branches
    year:Annotated[int,Field(ge=1 ,le=4)]
    age:Annotated[int,Field(ge=18)]

