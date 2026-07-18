from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    name: str
    middle_name: Optional[str]
    surname: str
    email: str
    date_of_birth: date


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: Optional[datetime]


class UserUpdate(BaseModel):
    email: str
    password: str

