from sqlmodel import JSON, Column, DateTime, SQLModel,Field,Relationship, Time, func
from typing import Annotated, List,Optional
from API.schemas.student_model import branches
from pydantic import EmailStr
import uuid
from datetime import datetime, time


class students(SQLModel,table=True):
    __tablename__="students_table"
    id:Optional[uuid.UUID]=Field(default_factory=uuid.uuid4,primary_key=True)
    name:str
    branch:branches
    year:Annotated[int,Field(ge=1 ,le=4)]
    age:Annotated[int,Field(ge=18)]
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(
            DateTime(timezone=True), 
            server_default=func.now(), 
            nullable=False
        )
    )
    admins:Optional["admins"]=Relationship(back_populates="students")
    added_by: Optional[uuid.UUID] = Field(default=None, foreign_key="admins_table.id")
    route_is: Optional[uuid.UUID] = Field(default=None, foreign_key="route_table.id")
    admins:Optional["route"]=Relationship(back_populates="students")
    


class admins(SQLModel,table=True):
    __tablename__="admins_table"
    id:Optional[uuid.UUID]=Field(default_factory=uuid.uuid4,primary_key=True)
    name:str
    email:EmailStr=Field(index=True)
    password_hash:str
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(
            DateTime(timezone=True), 
            server_default=func.now(), 
            nullable=False
        )
    )
    students:List["students"] = Relationship(back_populates= "admins")
    

class route(SQLModel,table=True):
    __tablename__="route_table"
    id:Optional[uuid.UUID]=Field(default_factory=uuid.uuid4,primary_key=True)
    route_name:str
    start_time:time=Field(sa_type=Time)
    stops:List[str]=Field(default_factory=List, sa_column=Column(JSON))
    is_active: bool = Field(default=True)
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(
            DateTime(timezone=True), 
            server_default=func.now(), 
            nullable=False
        )
    )
    delivery_partner_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="Delivery_Partner.id", unique=True
    )
    DeliveryPartner:Optional["DeliveryPartner"]=Relationship(back_populates="route")
    students:List["students"]=Relationship(back_populates="route")


class DeliveryPartner(SQLModel,table=True):
    __tablename__="Delivery_Partner"
    id:Optional[uuid.UUID]=Field(default_factory=uuid.uuid4,primary_key=True)
    name:str
    phone: str = Field(unique=True, index=True)
    vehicle_number: str = Field(unique=True)
    license_number: str = Field(unique=True)
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(
            DateTime(timezone=True), 
            server_default=func.now(), 
            nullable=False
        )
    )
    status: str = Field(default="offline")
    route:Optional["route"]=Relationship(back_populates="DeliveryPartner")
    





    