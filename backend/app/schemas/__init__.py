# Placeholder for schemas (Pydantic models)
from pydantic import BaseModel

# Camera schemas
class CameraBase(BaseModel):
    name: str
    location: str
    stream_url: str
    is_active: bool = True

class CameraCreate(CameraBase):
    pass

class CameraUpdate(BaseModel):
    name: str | None = None
    location: str | None = None
    stream_url: str | None = None
    is_active: bool | None = None

class Camera(CameraBase):
    id: int

    class Config:
        orm_mode = True

# User schemas
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True
