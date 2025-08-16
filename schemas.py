
from pydantic import BaseModel, EmailStr
from typing import Optional, List
import datetime

class MediaBase(BaseModel):
    title: str
    description: Optional[str] = None

class MediaCreate(MediaBase):
    pass

class MediaResponse(MediaBase):
    id: int
    file_path: str
    uploaded_at: datetime.datetime

    class Config:
        orm_mode = True


class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    media_files: List[MediaResponse] = []

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None
